#!/usr/bin/env python3
"""Pull the shop's active listings and reviews from the Etsy Open API v3 into src/etsy.json.

    ETSY_KEYSTRING=... ETSY_SHARED_SECRET=... python3 src/etsy_sync.py

Runs every morning in GitHub Actions (.github/workflows/etsy-sync.yml); build.py then merges etsy.json into the
catalogue (see merge() below). Images of listings that aren't hand-curated in products.py are saved to src/raw/etsy/.

Safety: if Etsy can't be reached or returns no listings, nothing is written, so the site never empties itself.
"""
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date as _date, timedelta as _timedelta
from pathlib import Path

SRC = Path(__file__).parent
DATA = Path(os.environ.get("MSW_ETSY_JSON") or SRC / "etsy.json")
IMG_DIR = Path(os.environ.get("MSW_ETSY_IMG") or SRC / "raw" / "etsy")
API = "https://openapi.etsy.com/v3/application"
SHOP_NAME = "TheMainStreetWonders"
MAX_IMAGES = 5


# ---------------------------------------------------------------- fetching
def _key_variants():
    key = os.environ.get("ETSY_KEYSTRING", "").strip()
    secret = os.environ.get("ETSY_SHARED_SECRET", "").strip()
    if not key:
        sys.exit("ETSY_KEYSTRING is not set")
    # Etsy has asked for "keystring:shared_secret" in x-api-key; older apps accept the keystring alone.
    return [f"{key}:{secret}", key] if secret else [key]


_KEYS = None


def get(path, **params):
    global _KEYS
    keys = _KEYS or _key_variants()
    url = f"{API}{path}" + (f"?{urllib.parse.urlencode(params)}" if params else "")
    last = None
    for k in keys:
        for attempt in range(3):
            req = urllib.request.Request(url, headers={"x-api-key": k, "User-Agent": "mainstreetwonders-site-sync"})
            try:
                with urllib.request.urlopen(req, timeout=30) as r:
                    _KEYS = [k]  # remember the form that works
                    return json.load(r)
            except urllib.error.HTTPError as e:
                last = f"{e.code} {e.read()[:300]!r}"
                if e.code in (401, 403):
                    break            # try the other key form
                if e.code == 429 or e.code >= 500:
                    time.sleep(2 * (attempt + 1))
                    continue
                raise SystemExit(f"Etsy API error on {path}: {last}")
            except urllib.error.URLError as e:
                last = str(e)
                time.sleep(2 * (attempt + 1))
    raise SystemExit(f"Etsy API refused {path}: {last}")


def _listing_record(l, imgs):
    price = l.get("price") or {}
    return {
        "listing_id": l["listing_id"],
        "state": l.get("state", "active"),
        "title": l["title"],
        "description": l.get("description", ""),
        "url": l.get("url", f'https://www.etsy.com/listing/{l["listing_id"]}'),
        "price": round(price["amount"] / price["divisor"], 2) if price else None,
        "currency": price.get("currency_code", "EUR"),
        "has_variations": l.get("has_variations", False),
        "quantity": l.get("quantity"),
        "tags": l.get("tags", []),
        "materials": l.get("materials", []),
        "dims": {k: l.get(k) for k in ("item_length", "item_width", "item_height", "item_dimensions_unit")},
        "featured_rank": l.get("featured_rank"),
        "images": [i["url_fullxfull"] for i in imgs[:MAX_IMAGES]],
        "image_alts": [i.get("alt_text") or "" for i in imgs[:MAX_IMAGES]],
        # any sale/discount fields Etsy returns are kept so the build can use them if present
        "sale": {k: v for k, v in l.items() if re.search(r"(^|_)(sale|discount)", k.lower()) and "after_sales" not in k.lower()},
    }


def listing_state(lid):
    """State of a listing that isn't active: 'sold_out' stays public on Etsy; deactivated/expired/deleted don't."""
    url = f"{API}/listings/{lid}"
    for k in (_KEYS or _key_variants()):
        req = urllib.request.Request(url, headers={"x-api-key": k, "User-Agent": "mainstreetwonders-site-sync"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                continue
            if e.code == 404:
                return None
            raise SystemExit(f"Etsy API error on listing {lid}: {e.code}")
    return None


def fetch(watch_ids=()):
    """watch_ids: listings we show (or showed) that may have left the active list; their state is looked up."""
    shops = get("/shops", shop_name=SHOP_NAME)["results"]
    shop = next(s for s in shops if s["shop_name"].lower() == SHOP_NAME.lower())
    shop_id = shop["shop_id"]

    listings, offset = [], 0
    while True:
        page = get(f"/shops/{shop_id}/listings/active", limit=100, offset=offset)
        listings += page["results"]
        offset += 100
        if offset >= page["count"]:
            break
    if not listings:
        raise SystemExit("Etsy returned no active listings; leaving the site as it is")

    out = []
    for l in listings:
        imgs = get(f'/listings/{l["listing_id"]}/images')["results"]
        imgs.sort(key=lambda i: i.get("rank", 0))
        out.append(_listing_record(l, imgs))

    active = {l["listing_id"] for l in out}
    for lid in sorted(set(watch_ids) - active):
        l = listing_state(lid)
        if l and l.get("state") == "sold_out":
            imgs = get(f"/listings/{lid}/images")["results"]
            imgs.sort(key=lambda i: i.get("rank", 0))
            out.append(_listing_record(l, imgs))

    reviews, offset = [], 0
    while True:
        page = get(f"/shops/{shop_id}/reviews", limit=100, offset=offset)
        reviews += page["results"]
        offset += 100
        if offset >= page["count"]:
            break
    reviews = [{
        "listing_id": r.get("listing_id"),
        "rating": r.get("rating"),
        "text": html.unescape(r.get("review") or "").strip(),   # Etsy sends &#39; etc.; the build escapes again
        "language": r.get("language"),
        "created": r.get("created_timestamp") or r.get("create_timestamp"),
    } for r in reviews]

    return {"shop_id": shop_id, "fetched": int(time.time()), "listings": out, "reviews": reviews}


def download_images(data, curated_ids):
    """Only listings without hand-picked photos need Etsy's images on disk."""
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    for l in data["listings"]:
        if l["listing_id"] in curated_ids or l.get("state") != "active":
            continue
        for n, url in enumerate(l["images"], 1):
            f = IMG_DIR / f'{l["listing_id"]}-{n}.jpg'
            if not f.exists():
                req = urllib.request.Request(url, headers={"User-Agent": "mainstreetwonders-site-sync"})
                with urllib.request.urlopen(req, timeout=60) as r:
                    f.write_bytes(r.read())


# ---------------------------------------------------------------- merging into the catalogue
def listing_id_of(product):
    m = re.search(r"/listing/(\d+)", product["etsy"])
    return int(m.group(1)) if m else None


def _slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60].rstrip("-")


def _sections(desc):
    """Split an Etsy description into prose paragraphs and 'Header:' blocks."""
    prose, blocks, cur = [], {}, None
    for raw in desc.replace("\r", "").split("\n"):
        line = raw.strip()
        if not line:
            continue
        if re.fullmatch(r"[A-Za-z][A-Za-z &']{1,30}:", line):
            cur = line[:-1].lower()
            blocks[cur] = []
        elif cur:
            blocks[cur].append(line.lstrip("•-* ").strip())
        else:
            prose.append(line)
    return prose, blocks


def _guess_section(title):
    t = title.lower()
    if "lamp" in t or "light" in t:
        return "lamps"
    if "map" in t or "atlas" in t:
        return "park-atlas"
    return "table-and-shelf"


def auto_product(l):
    from html import unescape
    name = unescape(l["title"]).split("|")[0].strip()
    desc = unescape(l["description"])
    prose, blocks = _sections(desc)
    tagline = ""
    for _ in range(3):         # leading heading lines and a quoted tagline, in either order
        if not prose:
            break
        if re.fullmatch(r"[\"“].*[\"”]", prose[0]):
            tagline = tagline or prose.pop(0).strip("\"“” ")
        elif len(prose[0]) < 70 and not re.search(r"[.!?]$", prose[0]):
            prose.pop(0)       # a title line such as "Phantom Manor Lantern"
        else:
            break
    intro = prose[:3] or [name]
    first = re.split(r"(?<=[.!?])\s", intro[0])[0]
    short = first if len(first) <= 170 else first[:167].rsplit(" ", 1)[0] + "…"
    details = (blocks.get("details") or blocks.get("what's included") or [])[:8]
    care = " ".join(blocks.get("care", [])) or "Wipe gently with a dry or slightly damp cloth. Keep away from direct heat and long spells of direct sunlight."
    imgs = sorted(IMG_DIR.glob(f'{l["listing_id"]}-*.jpg'), key=lambda f: int(f.stem.split("-")[-1]))
    alts = l.get("image_alts") or []
    slug_from_url = re.search(r"/listing/\d+/([a-z0-9-]+)", l["url"] or "")
    return dict(
        slug=_slugify(name) or (slug_from_url.group(1) if slug_from_url else str(l["listing_id"])),
        section=_guess_section(l["title"]),
        name=name,
        seo_title=name,
        tagline=tagline,
        short=short,
        price=f'{l["price"]:.2f}',
        price_note="from" if l.get("has_variations") else None,
        etsy=f'https://www.etsy.com/listing/{l["listing_id"]}',
        intro=intro,
        details=details,
        care=care,
        images=[(f, (alts[i] if i < len(alts) and alts[i] else f"{name}, photo {i + 1}"), False) for i, f in enumerate(imgs)],
        auto=True,
    )


def merge(products, reviews_fallback, overrides=None):
    """Apply etsy.json to the catalogue. Returns (products, reviews). Without etsy.json, returns the inputs."""
    if not DATA.exists():
        return products, reviews_fallback
    data = json.loads(DATA.read_text())
    live = {l["listing_id"]: l for l in data["listings"]}
    out = []
    for p in products:
        lid = listing_id_of(p)
        if lid not in live:
            # a brand-new listing can take a day or more to appear in Etsy's API: a product with listed="YYYY-MM-DD"
            # stays on the site for 7 days from that date (at its products.py price) while the API catches up
            lst = p.get("listed")
            if lst and _date.today() <= _date.fromisoformat(lst) + _timedelta(days=7):
                p["sold_out"] = False
                out.append(p)
            continue                     # deactivated, expired or deleted on Etsy: off the site
        l = live[lid]
        p["sold_out"] = l.get("state") == "sold_out"
        if l.get("price") is not None and not p.get("keep_price"):
            p["price"] = f'{l["price"]:.2f}'
        out.append(p)
    curated = {listing_id_of(p) for p in products}
    new = [l for l in data["listings"] if l["listing_id"] not in curated]
    new.sort(key=lambda l: (l.get("featured_rank") in (None, -1), l.get("featured_rank") or 0))
    for l in new:
        if any(IMG_DIR.glob(f'{l["listing_id"]}-*.jpg')):
            a = auto_product(l)
            a["sold_out"] = l.get("state") == "sold_out"
            out.append(a)
    out.sort(key=lambda p: bool(p.get("sold_out")))   # sold-out pieces go to the end of each grid

    # reviews: Etsy's text, with the buyer's first name kept where we already know it
    names = {text.strip().lower(): (who, item) for who, item, text in reviews_fallback}
    by_id = {listing_id_of(p): p["name"] for p in out}
    revs = []
    for r in sorted(data["reviews"], key=lambda r: r.get("created") or 0, reverse=True):
        if (r.get("rating") or 0) < 5 or not r["text"]:   # shown with five stars, so only 5-star ones
            continue
        text = html.unescape(r["text"])   # older etsy.json files hold Etsy's escaped text
        if overrides and text in overrides:
            who, text = overrides[text]   # hand-checked name + English text
            item = None
        elif is_english(r):
            who, item = names.get(text.lower(), ("Etsy buyer", None))
        elif r.get("text_en"):
            who, item, text = "Etsy buyer", None, html.unescape(r["text_en"])   # machine translation from the sync
        else:
            continue   # not English and not translated yet: never show the original on the English site
        item = item or by_id.get(r.get("listing_id")) or "Main Street Wonders"
        revs.append((who, item, text))
    return out, (revs[:8] or reviews_fallback)


# ---------------------------------------------------------------- review translation
def translate(text, lang):
    """English version of a review via MyMemory (free, no key, public review text only). None if it fails."""
    url = "https://api.mymemory.translated.net/get?" + urllib.parse.urlencode({"q": text, "langpair": f"{lang}|en"})
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "mainstreetwonders-site-sync"}),
                                    timeout=30) as r:
            d = json.load(r)
        out = html.unescape((d.get("responseData") or {}).get("translatedText") or "").strip()
        if d.get("responseStatus") == 200 and out and "MYMEMORY WARNING" not in out.upper():
            return out
    except (urllib.error.URLError, TimeoutError, ValueError):
        pass
    return None


def is_english(r):
    return (r.get("language") or "en").lower().startswith("en")


def translate_reviews(data, old):
    """Give every non-English review an English text_en, reusing earlier translations so each is fetched once."""
    done = {r["text"]: r["text_en"] for r in (old or {}).get("reviews", []) if r.get("text_en")}
    for r in data["reviews"]:
        if is_english(r) or not r["text"]:
            continue
        r["text_en"] = done.get(r["text"]) or translate(r["text"], r["language"].split("-")[0])
        if not r["text_en"]:
            print("could not translate yet (left off the site until a later run):", r["text"][:60])


def main():
    sys.path.insert(0, str(SRC))
    from products import PRODUCTS
    curated = {listing_id_of(p) for p in PRODUCTS}
    old = json.loads(DATA.read_text()) if DATA.exists() else None
    known = {l["listing_id"] for l in old["listings"]} if old else set()
    data = fetch(watch_ids=curated | known)
    download_images(data, curated)
    translate_reviews(data, old)
    DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    ids = {l["listing_id"] for l in data["listings"]}
    print(f'{sum(l["state"] == "active" for l in data["listings"])} active listings, '
          f'{sum(l["state"] == "sold_out" for l in data["listings"])} sold out, {len(data["reviews"])} reviews')
    print("new on Etsy (not hand-curated):", [l["title"][:50] for l in data["listings"] if l["listing_id"] not in curated] or "none")
    print("sold out:", [l["title"][:50] for l in data["listings"] if l["state"] == "sold_out"] or "none")
    print("removed from the site (deactivated/expired/deleted):", [p["name"] for p in PRODUCTS if listing_id_of(p) not in ids] or "none")
    sale_keys = sorted({k for l in data["listings"] for k in l["sale"]})
    print("sale/discount fields from Etsy:", sale_keys or "none")
    if old:
        print("price changes:", [(l["title"][:30], l["price"]) for l in data["listings"]
                                 if l["price"] != next((o["price"] for o in old["listings"] if o["listing_id"] == l["listing_id"]), l["price"])] or "none")


if __name__ == "__main__":
    main()
