#!/usr/bin/env python3
"""Build mainstreetwonders.com into ../docs (static HTML, ready for GitHub Pages).

    python3 build.py          # rebuild everything (images are cached)

Catalogue: products.py.  SEO copy (product extras, category pages, gift guides, About): content.py.
"""
import html
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import date, timedelta
from pathlib import Path

from PIL import Image, ImageOps

from content import ABOUT, CATEGORIES, EXTRA, GUIDES, HOLIDAY
from etsy_sync import merge
from films import FILMS, ROTATE_FROM
from products import ETSY_SHOP, FAQ, INSTAGRAM, PRODUCTS, REVIEW_OVERRIDES, REVIEWS, PROMO, SALE, SECTIONS, SHARE_HOST, SHARE_LINKS

PRODUCTS, REVIEWS = merge(PRODUCTS, REVIEWS, REVIEW_OVERRIDES)   # live prices, sold-out flags, new listings, reviews (if etsy.json exists)
PROMO_ON = bool(PROMO) and date.fromisoformat(PROMO["ends"][:10]) >= date.today()


def with_coupon(url):
    """Add the running promo code to an Etsy link; Etsy keeps it through the Share & Save redirect."""
    return f'{url}{"&" if "?" in url else "?"}coupon={PROMO["code"]}' if PROMO_ON else url


SHOP_URL = with_coupon(SHARE_LINKS.get("shop") or ETSY_SHOP)   # what visitors click: the Share & Save link when there is one


def buy_url(p):
    """The product's Share & Save link if we have one (Etsy only credits orders through those), else the plain one."""
    lid = int(p["etsy"].split("/listing/")[1].split("/")[0])
    return with_coupon(SHARE_LINKS.get(lid) or p["etsy"].replace("https://www.etsy.com", SHARE_HOST))

SRC = Path(__file__).parent
OUT = Path(os.environ.get("MSW_OUT") or SRC.parent / "docs")
DOMAIN = "https://mainstreetwonders.com"
SITE = "Main Street Wonders"
UMAMI_ID = "a35e0ee6-97aa-4584-928d-4e489158d6ab"   # Umami Cloud website ID (public, not a secret); empty = no analytics
WIDTHS = (480, 800, 1200, 1800)
TODAY = date.today().isoformat()
XMAS_POST = date(date.today().year, 12, 1) <= date.today() <= date(date.today().year, 12, 24)   # 2026-12-08: delivery by Christmas can't be promised
XMAS_NOTE = '<p class="xmas-note">Please note: orders placed now will not arrive before Christmas.</p>'   # 2026-12-19 their call: say plainly it won't arrive in time
XMAS_LINE = "Please note: orders placed now will not arrive before Christmas."


def _no_xmas(x):
    """The same content with the Christmas delivery line taken out (their call 2026-12-19: back to the normal
    wording from 25 December). The daily Etsy-sync rebuild publishes the change on its own."""
    if isinstance(x, str):
        return x.replace(" " + XMAS_LINE, "").replace(XMAS_LINE + " ", "").replace(XMAS_LINE, "")
    if isinstance(x, tuple):
        return tuple(_no_xmas(v) for v in x)
    if isinstance(x, list):
        return [_no_xmas(v) for v in x]
    if isinstance(x, dict):
        return {k: _no_xmas(v) for k, v in x.items()}
    return x


if not XMAS_POST:
    GUIDES, HOLIDAY, FAQ, EXTRA, CATEGORIES = (_no_xmas(v) for v in (GUIDES, HOLIDAY, FAQ, EXTRA, CATEGORIES))
_T = date.today()
SEASON = ("xmas" if (_T.month == 12 and _T.day <= 27) else
          "newyear" if (_T.month == 12 and _T.day >= 28) or (_T.month == 1 and _T.day <= 9) else "")
# 2026-12-08: Christmas decor 1-27 Dec, New Year decor 28 Dec - 9 Jan (site.js applies the same rule
# on the visitor's own date, so the switch doesn't wait for the daily rebuild)
ASSET_V = __import__("hashlib").sha1((SRC / "styles.css").read_bytes() + (SRC / "site.js").read_bytes()).hexdigest()[:8]
BY_SLUG = {p["slug"]: p for p in PRODUCTS}
SECTION_CAT = {"lamps": "lamps", "park-atlas": "park-atlas", "table-and-shelf": "coasters"}
for c in CATEGORIES:   # drop products no longer on Etsy; add auto-added ones by section
    c["products"] = [s for s in c["products"] if s in BY_SLUG] + [
        p["slug"] for p in PRODUCTS if p.get("auto") and SECTION_CAT.get(p["section"]) == c["slug"]
        and not (c["slug"] == "coasters" and "coaster" not in p["name"].lower())]
CAT_OF = {s: c["slug"] for c in CATEGORIES for s in c["products"]}   # product slug -> category page
FILMS = [f for f in FILMS if date.fromisoformat(f["date"]) <= date.today() + timedelta(days=1)]   # on the site a day early, hidden
FILM_DATES = [f["date"] for f in __import__("films").FILMS]
PAGES = []                                                    # (path, [image stems]) for the sitemap

e = html.escape


def lead_img(slug, n=0):
    """First photo of a product, or of the first product still on sale if that one has left Etsy."""
    p = BY_SLUG.get(slug) or PRODUCTS[0]
    return p["_img"][min(n, len(p["_img"]) - 1)]


# ---------------------------------------------------------------- images
def make_image(src: Path, stem: str):
    """Write stem-<w>.webp for each width (+ stem.jpg for social cards). Returns (w, h) of the largest."""
    out = OUT / "img"
    out.mkdir(parents=True, exist_ok=True)
    targets = [out / f"{stem}-{w}.webp" for w in WIDTHS] + [out / f"{stem}.jpg"]
    if not src.exists():
        if all(t.exists() for t in targets):
            return Image.open(targets[-2]).size
        raise SystemExit(f"missing photo {src} and no built copy of {stem}")
    if not all(t.exists() and t.stat().st_mtime >= src.stat().st_mtime for t in targets):
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        for w in WIDTHS:
            r = im.copy()
            if r.width > w:
                r = r.resize((w, round(r.height * w / r.width)), Image.LANCZOS)
            r.save(out / f"{stem}-{w}.webp", "WEBP", quality=88, method=6)
        j = im.copy()
        j.thumbnail((1200, 1200), Image.LANCZOS)
        j.save(out / f"{stem}.jpg", "JPEG", quality=84, optimize=True, progressive=True)
    return Image.open(out / f"{stem}-{WIDTHS[-1]}.webp").size


def srcset(stem, w):
    """One entry per real width: files at or above the source width are all the same size, keep the first."""
    out = []
    for x in WIDTHS:
        out.append(f"/img/{stem}-{x}.webp {min(x, w)}w")
        if x >= w:
            break
    return ", ".join(out)


def picture(stem, alt, size, sizes, cls="", eager=False):
    w, h = size
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="/img/{stem}-1200.webp" srcset="{srcset(stem, w)}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{e(alt)}" {load} decoding="async">')


def preload(stem, size, sizes):
    return (f'<link rel="preload" as="image" href="/img/{stem}-1200.webp" imagesrcset="{srcset(stem, size[0])}" '
            f'imagesizes="{sizes}" fetchpriority="high">\n')


# ---------------------------------------------------------------- shared bits
def ld_script(objs):
    return "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in objs)


def faq_html(items):
    return "".join(f"""
<details class="faq-item">
  <summary>{e(q)}</summary>
  <p>{e(a)}</p>
</details>""" for q, a in items)


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(trail)]}


def crumbs_html(trail):
    parts = [f'<a href="{u}">{e(n)}</a>' for n, u in trail[:-1]] + [f"<span>{e(trail[-1][0])}</span>"]
    sep = ' <span aria-hidden="true">/</span> '
    return f'<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb">{sep.join(parts)}</nav></div>'


SALE_ON = bool(SALE) and date.fromisoformat(SALE["ends"][:10]) >= date.today()


def money(v):
    return f"€{v:.2f}".replace(".00", "")


def sale_price(p):
    """The sale price as a string ("43.20"), or None when this product isn't in a running sale."""
    if not SALE_ON or p.get("sold_out") or p["slug"] in SALE["exclude"]:
        return None
    return f'{float(p["price"]) * (100 - SALE["percent"]) / 100:.2f}'


def price_html(p):
    if p.get("sold_out"):
        return '<span class="sold">Sold out</span>'
    pre = '<span class="from">from</span> ' if p["price_note"] == "from" else ""
    full = f'{pre}€{p["price"].removesuffix(".00")}'
    sp = sale_price(p)
    if not sp:
        return full
    # sale-on / sale-off: site.js swaps them when the sale ends, before the next rebuild drops the sale
    return (f'<span class="sale-on"><s class="was">€{p["price"].removesuffix(".00")}</s> '
            f'<span class="now">{pre}{money(float(sp))}</span></span><span class="sale-off" hidden>{full}</span>')


def promo_note(p):
    """Product page: a note about the website promo code (none while a sale runs or when sold out)."""
    if not PROMO_ON or SALE_ON or p.get("sold_out"):
        return ""
    pc = PROMO
    return (f'<p class="promo-note promo-on"><span class="promo-price">{pc["percent"]}% discount</span> with code '
            f'<strong>{pc["code"]}</strong><br>On the whole shop until {e(pc["ends_label"])}, '
            f'just enter it at checkout on Etsy.</p>')


def sale_tag(p):
    return f'<span class="sale-tag sale-on">{SALE["percent"]}% off</span>' if sale_price(p) else ""


def card(p, heading="h3", sizes="(max-width: 640px) 100vw, (max-width: 1100px) 50vw, 380px"):
    stem, alt, size = p["_img"][0]
    return f"""
<article class="card">
  <a class="card-media" href="/{p["slug"]}/" tabindex="-1" aria-hidden="true">
    {picture(stem, alt, size, sizes)}{'<span class="sold-tag">Sold out</span>' if p.get("sold_out") else ""}{sale_tag(p)}
  </a>
  <div class="card-body">
    <{heading} class="card-title"><a href="/{p["slug"]}/">{e(p["name"])}</a></{heading}>
    <p class="card-text">{e(p["short"])}</p>
    <div class="card-foot">
      <span class="price">{price_html(p)}</span>
      {buy_button(p, "btn-sm")}
    </div>
  </div>
</article>"""


def buy_button(p, size=""):
    if p.get("sold_out"):
        return f'<a class="btn btn-outline {size}" href="{SHOP_URL}" rel="noopener" data-umami-event="Etsy shop" data-umami-event-from="{e(p["name"])} (sold out)">See the shop <span aria-hidden="true">↗</span></a>'
    return f'<a class="btn btn-red {size}" href="{buy_url(p)}" rel="noopener" data-umami-event="Buy on Etsy" data-umami-event-product="{e(p["name"])}">Buy on Etsy <span aria-hidden="true">↗</span></a>'


def grid(items):
    items = sorted(items, key=lambda p: bool(p.get("sold_out")))   # sold-out last
    if len(items) == 2:
        return f'<div class="grid grid-2">{"".join(card(p, sizes="(max-width: 640px) 100vw, 580px") for p in items)}</div>'
    return f'<div class="grid">{"".join(card(p) for p in items)}</div>'


CTA = f"""
<section class="cta-band">
  <div class="wrap cta-inner">
    <h2>Bring a wonder home</h2>
    <p>Every piece is sold through our Etsy shop, with secure checkout and tracked shipping across the EU.</p>
    <div class="hero-ctas">
      <a class="btn btn-gold" href="{SHOP_URL}" rel="noopener" data-umami-event="Etsy shop">Shop on Etsy <span aria-hidden="true">↗</span></a>
      <a class="btn btn-ghost" href="{INSTAGRAM}" rel="noopener" data-umami-event="Instagram">Follow on Instagram</a>
    </div>
  </div>
</section>"""

ORG = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "@id": DOMAIN + "/#org",
    "name": SITE,
    "url": DOMAIN + "/",
    "logo": DOMAIN + "/img/logo-512.png",
    "description": "Disney park inspired lamps, coasters and 3D printed park maps, designed and made by hand in Lisbon, Portugal.",
    "address": {"@type": "PostalAddress", "addressLocality": "Lisbon", "addressCountry": "PT"},
    "founder": {"@type": "Person", "name": "Bernardo"},
    "areaServed": "European Union",
    "sameAs": [ETSY_SHOP, INSTAGRAM],
    "parentOrganization": {"@type": "Organization", "name": "The Main Street News", "url": "https://themainstreetnews.com"},
}


# ---------------------------------------------------------------- page shell
def promo_banner():
    pc = PROMO
    return (f'<a class="sale-banner promo-banner promo-on" href="{SHOP_URL}" rel="noopener" data-umami-event="Promo banner">'
            f'Website exclusive: {pc["percent"]}% off the whole Etsy shop with code <strong>{pc["code"]}</strong>, until {e(pc["ends_label"])} '
            f'<span aria-hidden="true">↗</span></a>')


def sale_popup():
    until = f' The sale runs until {e(SALE["ends_label"])}.' if SALE["ends_label"] else ""
    return f"""<dialog class="promo-pop sale-pop" id="promo-pop" data-key="{SALE["popup"]}" aria-labelledby="promo-h">
  <button class="promo-x" type="button" data-promo-close aria-label="Close">×</button>
  <h2 class="promo-big" id="promo-h">{e(SALE["name"])}</h2>
  <p class="sale-pop-off">{SALE["percent"]}% off everything in our Etsy shop</p>
  <p>The prices are already lowered, so you don't need a code.{until}</p>
  <a class="btn btn-red promo-go" href="{SHOP_URL}" rel="noopener" data-umami-event="Sale popup shop">Shop the sale on Etsy <span aria-hidden="true">↗</span></a>
  <button class="promo-later" type="button" data-promo-close>Maybe later</button>
</dialog>"""


def promo_popup():
    pc = PROMO
    return f"""<dialog class="promo-pop" id="promo-pop" data-key="{pc["code"]}" aria-labelledby="promo-h">
  <button class="promo-x" type="button" data-promo-close aria-label="Close">×</button>
  <p class="promo-big">{pc["percent"]}% off</p>
  <h2 id="promo-h">everything in our Etsy shop</h2>
  <p>Our end-of-year thank you, valid until {e(pc["ends_label"])}. The button below takes you to the shop with the code already applied.</p>
  <div class="promo-code"><span>{pc["code"]}</span><button type="button" class="promo-copy" data-umami-event="Promo copy code">Copy</button></div>
  <a class="btn btn-red promo-go" href="{SHOP_URL}" rel="noopener" data-umami-event="Promo popup shop">Shop on Etsy with {pc["percent"]}% off <span aria-hidden="true">↗</span></a>
  <button class="promo-later" type="button" data-promo-close>Maybe later</button>
</dialog>"""


def with_prices(text):
    """{price:<slug>} in page descriptions -> that product's current Etsy price, so no price is typed in by hand."""
    import re
    by_slug = {p["slug"]: p for p in PRODUCTS}
    return re.sub(r"\{price:([a-z0-9-]+)\}", lambda m: money(float(by_slug[m.group(1)]["price"])), text)


def page(path, title, description, body, og_image, jsonld, extra_head="", og_type="website", images=()):
    PAGES.append((path, list(images)))
    url = DOMAIN + path
    suffix = f" | {SITE}"
    if title.endswith(suffix):
        title = title[: -len(suffix)]
    if SITE not in title:   # brand first, so it reads "Main Street Wonders | ..." in the browser tab
        title = f"{SITE} | {title}"
    nav = "".join(f'<a href="/{c["slug"]}/">{e(c["nav"])}</a>' for c in CATEGORIES)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="en_GB">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#BD0016">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.png" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/dm-serif-display-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/jost-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css?v={ASSET_V}">
{extra_head}{ld_script(jsonld)}
</head>
<body{f' class="{SEASON}"' if SEASON else ""}{f' data-sale-ends="{SALE["ends"]}"' if SALE_ON else ""}{f' data-promo-ends="{PROMO["ends"]}" data-promo-code="{PROMO["code"]}"' if PROMO_ON else ""}>
<a class="skip" href="#main">Skip to content</a>
{f'<a class="sale-banner sale-on" href="{SHOP_URL}" rel="noopener" data-umami-event="Sale banner">{e(SALE["banner"])} <span aria-hidden="true">↗</span></a>' if SALE_ON else ""}
{promo_banner() if PROMO_ON and not SALE_ON else ""}
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="{SITE} home"><span>Main Street <em>Wonders</em></span></a>
    <nav class="nav" aria-label="Main">
      {nav}
      <a href="/{GUIDES[0]["slug"]}/">Gift ideas</a>
      <a href="/films/"{when(FILM_DATES[0])}>Films</a>
      <a href="/about/">About</a>
    </nav>
    <a class="btn btn-red btn-sm" href="{SHOP_URL}" rel="noopener" data-umami-event="Etsy shop">Etsy shop</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">Main Street Wonders</p>
      <p>Park-inspired lamps, coasters and maps, designed and 3D printed by hand in Lisbon, Portugal. Shipping across the European Union.</p>
    </div>
    <div>
      <p class="footer-h">Shop</p>
      <ul>{"".join(f'<li><a href="/{p["slug"]}/">{e(p["name"])}</a></li>' for p in PRODUCTS)}</ul>
    </div>
    <div>
      <p class="footer-h">Explore</p>
      <ul>
        {"".join(f'<li><a href="/{c["slug"]}/">{e(c["title"].split(",")[0])}</a></li>' for c in CATEGORIES)}
        {"".join(f'<li><a href="/{g["slug"]}/">{e(g["h1"])}</a></li>' for g in GUIDES)}
        <li{when(FILM_DATES[0])}><a href="/films/">Our films</a></li>
        <li><a href="/about/">About us</a></li>
      </ul>
      <p class="footer-h footer-h2">Follow</p>
      <ul>
        <li><a href="{SHOP_URL}" rel="noopener" data-umami-event="Etsy shop">Etsy: TheMainStreetWonders</a></li>
        <li><a href="{INSTAGRAM}" rel="noopener" data-umami-event="Instagram">Instagram: @mainstreetwonders</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap fine">
    <p>Unofficial fan-made products, not affiliated with, licensed or endorsed by The Walt Disney Company. Disney, Disneyland and the names of parks and attractions are trademarks of their owners and are used only to describe what each piece is inspired by.</p>
    <p class="parent">Main Street Wonders is part of <a href="https://themainstreetnews.com" rel="noopener">The Main Street News</a>.</p>
    <p>© {date.today().year} Main Street Wonders · Lisbon, Portugal</p>
  </div>
</footer>
{sale_popup() if SALE_ON and SALE.get("popup") else promo_popup() if PROMO_ON else ""}
<script src="/site.js?v={ASSET_V}" defer></script>
{f'<script defer src="https://cloud.umami.is/script.js" data-website-id="{UMAMI_ID}" data-domains="mainstreetwonders.com,www.mainstreetwonders.com"></script>' if UMAMI_ID else ""}
</body>
</html>
"""


_IMG_V = {}


def _img_v(m):
    """/img/x.webp -> /img/x.webp?v=<content hash>: a photo changed under the same name gets a new address, so
    browsers and Cloudflare (max-age 4 h) can't keep showing the old one (2026-12-19: "the main photo is the wrong shade")."""
    name = m.group(1)
    if name not in _IMG_V:
        f = OUT / name.lstrip("/")
        _IMG_V[name] = hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.exists() else ""
    return f"{name}?v={_IMG_V[name]}" if _IMG_V[name] else name


def write(path, html_):
    f = OUT / path.strip("/") / "index.html" if path != "/" else OUT / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    html_ = re.sub(r"(/img/[\w.-]+\.(?:webp|jpg|jpeg|png))(?![\w?])", _img_v, html_)
    f.write_text(html_)


# ---------------------------------------------------------------- home
def build_home():
    hero = ("three-lamps", "The Space Mountain, Sleeping Beauty Castle and Spaceship Earth lamps, lit side by side in front of a window at night", make_image(SRC / "raw" / "three-lamps.jpg", "three-lamps"))
    # until 9 January 2027 the same picture with small fireworks outside (marketing/new_year_2027_website/make_hero.py)
    ny = None
    if TODAY <= "2027-01-09":
        ny = ("three-lamps-new-year", hero[1] + " with small fireworks in the sky", make_image(SRC / "raw" / "three-lamps-new-year.jpg", "three-lamps-new-year"))
    top = ny or hero
    story = make_image(Path(__import__("products").CASTLE / "IMG_6327_edit_2400.jpg"), "story-castle-unlit")
    cat_for_section = {"lamps": "lamps", "park-atlas": "park-atlas", "table-and-shelf": "coasters"}
    more_label = {"lamps": "All lamps", "park-atlas": "More about Park Atlas", "coasters": "All coasters"}

    sections = []
    for key, title, blurb in SECTIONS:
        items = [p for p in PRODUCTS if p["section"] == key]
        cat = cat_for_section.get(key)
        link = f' <a class="more-link" href="/{cat}/">{more_label[cat]} →</a>' if cat else ""
        sections.append(f"""
<section class="collection" id="{key}" aria-labelledby="h-{key}">
  <div class="wrap">
    <div class="section-head">
      <h2 id="h-{key}">{e(title)}</h2>
      <p>{e(blurb)}{link}</p>
    </div>
    {grid(items)}
  </div>
</section>""")

    holiday_card = ""
    if date.fromisoformat(HOLIDAY["home_until"]) >= date.today():
        hp = make_image(SRC / HOLIDAY["poster"], "holiday-2026")
        holiday_card = f"""
<section class="wrap holiday" aria-label="Happy holidays"{when(until=HOLIDAY["home_until"])}>
  <a class="guide-card holiday-card" href="/{HOLIDAY["slug"]}/" data-umami-event="Holiday card">
    {picture("holiday-2026", "", hp, "(max-width: 1100px) 100vw, 1100px")}
    <span class="guide-card-text"><span class="guide-card-title">{e(HOLIDAY["h1"])}</span>
    <span>Watch our Christmas film ▶</span></span>
  </a>
</section>"""
    guide_cards = "".join(f"""
<a class="guide-card" href="/{g["slug"]}/">
  {picture(lead_img(g["image"])[0], "", lead_img(g["image"])[2], "(max-width: 640px) 100vw, 560px")}
  <span class="guide-card-text"><span class="guide-card-title">{e(g["h1"])}</span>
  <span>{e(g["meta"].split(":")[0])} →</span></span>
</a>""" for g in GUIDES)

    reviews = "".join(f"""
<figure class="review">
  <div class="stars" aria-label="5 out of 5 stars">★★★★★</div>
  <blockquote>“{e(text)}”</blockquote>
  <figcaption>{e(who)} <span>on the {e(item)}</span></figcaption>
</figure>""" for who, item, text in REVIEWS)

    body = f"""
<section class="hero">
  {f'<div class="hero-photo"{when(until="2027-01-09")}>{picture(ny[0], ny[1], ny[2], "100vw", eager=True)}</div>' if ny else ""}
  <div class="hero-photo"{when("2027-01-10") if ny else ""}>{picture(hero[0], hero[1], hero[2], "100vw", eager=not ny)}</div>
  <div class="wrap hero-copy">
    <h1>Wonders of history, discovery &amp; ageless fantasy</h1>
    <p class="lede">Disney park inspired lamps, coasters and 3D printed park maps from Disneyland Paris and Walt Disney World, made by hand in Lisbon and shipped across the EU.</p>
    <div class="hero-ctas">
      <a class="btn btn-gold" href="#lamps">See the collection</a>
      <a class="btn btn-ghost" href="{SHOP_URL}" rel="noopener" data-umami-event="Etsy shop">Our Etsy shop <span aria-hidden="true">↗</span></a>
    </div>
  </div>
</section>

<p class="trust wrap">Rated 5.0 on Etsy · Handmade in Lisbon · Tracked shipping across the EU · Secure checkout through Etsy</p>

{"".join(sections)}
{holiday_card}
{films_home()}

<section class="collection guides" aria-labelledby="h-guides">
  <div class="wrap">
    <div class="section-head">
      <h2 id="h-guides">Gift ideas</h2>
      <p>Shopping for a Disney fan? Start here.</p>
    </div>
    <div class="guide-grid">{guide_cards}</div>
  </div>
</section>

<section class="story" id="story" aria-labelledby="h-story">
  <div class="wrap story-grid">
    <div class="story-media">
      {picture("story-castle-unlit", "The castle lamp switched off: white 3D printed towers and spires", story, "(max-width: 900px) 100vw, 520px")}
    </div>
    <div class="story-copy">
      <h2 id="h-story">The magic of Main Street doesn't have to end when you leave the park</h2>
      <p>Every visit to a park begins the same way: you step onto Main Street and something changes. The smell of popcorn, the warm glow of the shopfront lights, the feeling that something wonderful is just around the corner.</p>
      <p>Main Street Wonders is a small independent shop in Lisbon. We design every piece ourselves and 3D print it by hand in plant-based PLA. We're not a factory: we're fans, makers and storytellers, and every piece is a small part of a bigger story.</p>
      <p class="sign">Bernardo, founder and designer</p>
      <p><a class="more-link" href="/about/">More about us and how our pieces are made →</a></p>
    </div>
  </div>
</section>

<section class="reviews" aria-labelledby="h-reviews">
  <div class="wrap">
    <div class="section-head">
      <h2 id="h-reviews">What customers say</h2>
      <p>Reviews from our Etsy shop.</p>
    </div>
    {carousel(reviews, "Customer reviews", auto=True)}
  </div>
</section>

<section class="faq" id="faq" aria-labelledby="h-faq">
  <div class="wrap faq-wrap">
    <h2 id="h-faq">Questions</h2>
    {faq_html(FAQ)}
  </div>
</section>
{CTA}"""

    jsonld = [
        ORG,
        {"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": DOMAIN + "/",
         "publisher": {"@id": DOMAIN + "/#org"}},
        {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/{p['slug']}/", "name": p["name"]}
            for i, p in enumerate(PRODUCTS)]},
        faq_ld(FAQ),
    ]
    write("/", page("/", "Main Street Wonders | Disney Park Inspired Lamps, Coasters & Park Maps",
                    "Disneyland Paris and Walt Disney World inspired lamps, coasters and 3D printed park maps, "
                    "designed and handmade in Lisbon, Portugal. Shipped across the EU.",
                    body, f"/img/{hero[0]}.jpg", jsonld, extra_head=preload(top[0], top[2], "100vw"),
                    images=[hero[0]] + [p["_img"][0][0] for p in PRODUCTS]))


def carousel(figs, label, narrow=False, auto=False):
    """Swipeable row of review cards: 1 per view on phones, 3 on desktop (2 in the narrow product column).
    Plain scroll-snap, so it still scrolls with JavaScript off; site.js only wires the arrows."""
    return f"""<div class="carousel{' carousel-narrow' if narrow else ''}"{' data-autoplay="5000"' if auto else ''} role="region" aria-roledescription="carousel" aria-label="{label}">
  <div class="carousel-track" tabindex="0">{figs}</div>
  <div class="carousel-nav">
    <button type="button" class="carousel-btn" data-dir="-1" aria-label="Previous reviews">←</button>
    <button type="button" class="carousel-btn" data-dir="1" aria-label="Next reviews">→</button>
  </div>
</div>"""


# ---------------------------------------------------------------- product pages
def product_reviews(p):
    """This product's Etsy reviews as plain text on its page. Deliberately NOT Review / AggregateRating markup:
    Google's review-snippet rules forbid ratings taken from another site (Etsy), and breaking them can cost the
    product's rich results."""
    mine = [(who, text) for who, item, text in REVIEWS if item == p["name"]]
    if not mine:
        return ""
    figs = "".join(f'''<figure class="review"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div>
<blockquote>“{e(text)}”</blockquote><figcaption>{e(who)}</figcaption></figure>''' for who, text in mine)
    track = carousel(figs, "Reviews", narrow=True) if len(mine) > 1 else f'<div class="product-reviews">{figs}</div>'
    return f'<h2>Reviews</h2>{track}<p class="note-small">From our Etsy shop.</p>'


def default_extra(p):
    """SEO copy for a product added automatically from Etsy (no hand-written entry in content.py)."""
    price = "" if p.get("sold_out") else f' {"From " if p["price_note"] else ""}€{p["price"].removesuffix(".00")}.'
    meta = f'{p["short"]} Handmade in Lisbon, shipped across the EU.{price}'
    return dict(seo_title=p["seo_title"][:60], meta=meta[:160], specs=[], gift=None, faq=[])


def build_product(p):
    x = EXTRA.get(p["slug"]) or default_extra(p)
    imgs = p["_img"]
    main = imgs[0]
    cat = CAT_OF.get(p["slug"])
    if cat:
        c = next(c for c in CATEGORIES if c["slug"] == cat)
        trail = [("Home", "/"), (c["nav"], f"/{cat}/"), (p["name"], f"/{p['slug']}/")]
    else:
        trail = [("Home", "/"), (p["name"], f"/{p['slug']}/")]
    thumbs = "".join(
        f'<li><button type="button" class="thumb{" is-active" if i == 0 else ""}" '
        f'data-src="/img/{s}-1200.webp" data-srcset="{srcset(s, sz[0])}" '
        f'data-alt="{e(a)}" aria-label="Show photo {i + 1}">'
        f'<img src="/img/{s}-480.webp" width="96" height="72" alt="" loading="lazy"></button></li>'
        for i, (s, a, sz) in enumerate(imgs))
    specs = "".join(f"<tr><th scope=\"row\">{e(k)}</th><td>{e(v)}</td></tr>" for k, v in x["specs"])
    details = "".join(f"<li>{e(d)}</li>" for d in p.get("details", []))
    intro = "".join(f"<p>{e(t)}</p>" for t in p["intro"])
    others = [q for q in PRODUCTS if q is not p]
    others.sort(key=lambda q: q["section"] != p["section"])   # same section first
    more = "".join(card(q) for q in others[:3])

    body = f"""
{crumbs_html(trail)}
<article class="wrap product">
  <div class="gallery">
    <div class="gallery-main">
      {picture(main[0], main[1], main[2], "(max-width: 900px) 100vw, 640px", cls="js-main", eager=True)}
    </div>
    <ul class="thumbs">{thumbs}</ul>
  </div>
  <div class="product-info">
    <h1>{e(p["name"])}</h1>
    {f'<p class="tagline">“{e(p["tagline"])}”</p>' if p.get("tagline") else ""}
    <p class="product-price">{price_html(p)}</p>
    {f'<p class="sale-note sale-on">{e(SALE["name"])}: {SALE["percent"]}% off{" until " + e(SALE["ends_label"]) if SALE["ends_label"] else ""} on Etsy.</p>' if sale_price(p) else ""}
    {promo_note(p)}
    {buy_button(p, "btn-lg")}
    {XMAS_NOTE if XMAS_POST and not p.get("sold_out") else ""}
    <p class="buy-note">{"Sold out for now. Follow us on Instagram to hear when it's back." if p.get("sold_out") else "Secure checkout on Etsy · Handmade in Lisbon · Ships across the EU with tracking"}</p>
    <div class="prose">{intro}</div>
    {f'<h2>Specifications</h2><table class="specs"><tbody>{specs}</tbody></table>' if specs else ""}
    {f'<h2>Details</h2><ul class="details">{details}</ul>' if details and not specs else ""}
    {f'<h2>A gift for</h2><p>{e(x["gift"])}</p>' if x.get("gift") else ""}
    <h2>Care</h2>
    <p>{e(p["care"])}</p>
    {product_reviews(p)}
    {f'<h2>Questions</h2><div class="faq-inline">{faq_html(x["faq"])}</div>' if x.get("faq") else ""}
  </div>
</article>
{films_product(p)}
<section class="collection more" aria-labelledby="h-more">
  <div class="wrap">
    <div class="section-head"><h2 id="h-more">You might also like</h2></div>
    <div class="grid">{more}</div>
  </div>
</section>"""

    sku = p["etsy"].split("/listing/")[1].split("/")[0]
    product_ld = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": p["name"],
        "description": " ".join(p["intro"]),
        "image": [f"{DOMAIN}/img/{s}.jpg" for s, *_ in imgs[:5]],
        "brand": {"@type": "Brand", "name": SITE},
        "manufacturer": {"@id": DOMAIN + "/#org"},
        "sku": sku,
        "material": "PLA",
        "countryOfOrigin": "PT",
        "category": next(t for k, t, _ in SECTIONS if k == p["section"]),
        "url": f"{DOMAIN}/{p['slug']}/",
        "offers": {
            "@type": "Offer",
            "url": p["etsy"],
            "priceCurrency": "EUR",
            "price": sale_price(p) or p["price"],
            **({"priceValidUntil": SALE["ends"][:10]} if sale_price(p) and SALE["ends_label"] else {}),
            "availability": "https://schema.org/" + ("SoldOut" if p.get("sold_out") else "InStock"),
            "itemCondition": "https://schema.org/NewCondition",
            "seller": {"@id": DOMAIN + "/#org"},
        },
    }
    og_extra = (f'<meta property="product:price:amount" content="{sale_price(p) or p["price"]}">\n'
                f'<meta property="product:price:currency" content="EUR">\n'
                f'<meta property="product:availability" content="{"out of stock" if p.get("sold_out") else "in stock"}">\n'
                f'<meta property="product:brand" content="{SITE}">\n'
                + preload(main[0], main[2], "(max-width: 900px) 100vw, 640px"))
    path = f"/{p['slug']}/"
    write(path, page(path, f'{x["seo_title"]} | {SITE}', x["meta"], body, f"/img/{main[0]}.jpg",
                     [product_ld, crumbs_ld(trail), faq_ld(x["faq"])], extra_head=og_extra, og_type="product",
                     images=[s for s, *_ in imgs]))


# ---------------------------------------------------------------- category pages
def build_category(c):
    items = [BY_SLUG[s] for s in c["products"]]
    if not items:
        return
    trail = [("Home", "/"), (c["nav"], f"/{c['slug']}/")]
    also = ""
    if c["also"]:
        s, text = c["also"]
        also = "" if s not in BY_SLUG else f'<p class="also">{e(text)} <a class="more-link" href="/{s}/">{e(BY_SLUG[s]["name"])} →</a></p>'
    guides = "".join(f'<li><a href="/{g["slug"]}/">{e(g["h1"])}</a></li>' for g in GUIDES)
    body = f"""
{crumbs_html(trail)}
<section class="wrap cat-head">
  <h1>{e(c["h1"])}</h1>
  {"".join(f"<p>{e(t)}</p>" for t in c["intro"])}
</section>
<section class="collection cat-grid" aria-label="{e(c["nav"])}">
  <div class="wrap">
    {grid(items)}
    {also}
  </div>
</section>
<section class="faq" aria-labelledby="h-cfaq">
  <div class="wrap faq-wrap">
    <h2 id="h-cfaq">Questions</h2>
    {faq_html(c["faq"])}
    <p class="also">Gift guides: </p><ul class="inline-links">{guides}</ul>
  </div>
</section>
{CTA}"""
    jsonld = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": c["title"], "url": f"{DOMAIN}/{c['slug']}/",
         "description": c["meta"], "isPartOf": {"@type": "WebSite", "name": SITE, "url": DOMAIN + "/"},
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/{p['slug']}/", "name": p["name"]}
             for i, p in enumerate(items)]}},
        crumbs_ld(trail),
        faq_ld(c["faq"]),
    ]
    path = f"/{c['slug']}/"
    write(path, page(path, f'{c["title"]} | {SITE}', c["meta"], body, f"/img/{items[0]['_img'][0][0]}.jpg",
                     jsonld, images=[p["_img"][0][0] for p in items]))


# ---------------------------------------------------------------- articles (guides + about)
def feature(slug, text):
    if slug not in BY_SLUG:
        return ""                      # no longer on Etsy
    p = BY_SLUG[slug]
    stem, alt, size = p["_img"][0]
    return f"""
<div class="feature">
  <a class="feature-media" href="/{slug}/">{picture(stem, alt, size, "(max-width: 760px) 100vw, 320px")}</a>
  <div class="feature-body">
    <h3><a href="/{slug}/">{e(p["name"])}</a></h3>
    <p>{e(text)}</p>
    <p class="feature-foot"><span class="price">{price_html(p)}</span>
      <a class="btn btn-outline btn-sm" href="/{slug}/">Details</a>
      {buy_button(p, "btn-sm")}</p>
  </div>
</div>"""


def blocks_html(blocks):
    out = []
    for b in blocks:
        if b[0] == "p":
            out.append(f"<p>{e(b[1])}</p>")
        elif b[0] == "h2":
            out.append(f"<h2>{e(b[1])}</h2>")
        elif b[0] == "product":
            out.append(feature(b[1], b[2]))
    return "\n".join(out)


def build_guide(g):
    lead = lead_img(g["image"])
    trail = [("Home", "/"), (g["h1"], f"/{g['slug']}/")]
    others = "".join(f'<li><a href="/{o["slug"]}/">{e(o["h1"])}</a></li>' for o in GUIDES if o is not g)
    cats = "".join(f'<li><a href="/{c["slug"]}/">{e(c["h1"])}</a></li>' for c in CATEGORIES)
    body = f"""
{crumbs_html(trail)}
<article class="wrap article">
  <h1>{e(g["h1"])}</h1>
  <p class="byline">By Main Street Wonders · <time datetime="{g["date"]}">{date.fromisoformat(g["date"]).strftime("%-d %B %Y")}</time></p>
  <div class="article-lead">{picture(lead[0], lead[1], lead[2], "(max-width: 820px) 100vw, 780px", eager=True)}</div>
  {blocks_html(g["body"])}
  <h2>Keep browsing</h2>
  <ul class="inline-links">{cats}{others}</ul>
</article>
{CTA}"""
    slugs = [b[1] for b in g["body"] if b[0] == "product" and b[1] in BY_SLUG]
    jsonld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["meta"],
         "image": [f"{DOMAIN}/img/{lead[0]}.jpg"], "datePublished": g["date"], "dateModified": TODAY,
         "author": {"@id": DOMAIN + "/#org", "@type": "Organization", "name": SITE},
         "publisher": {"@id": DOMAIN + "/#org", "@type": "Organization", "name": SITE,
                       "logo": {"@type": "ImageObject", "url": DOMAIN + "/img/logo-512.png"}},
         "mainEntityOfPage": f"{DOMAIN}/{g['slug']}/",
         "mentions": [{"@type": "Product", "name": BY_SLUG[s]["name"], "url": f"{DOMAIN}/{s}/"} for s in slugs]},
        crumbs_ld(trail),
    ]
    path = f"/{g['slug']}/"
    write(path, page(path, f'{g["title"]} | {SITE}', g["meta"], body, f"/img/{lead[0]}.jpg", jsonld,
                     extra_head=preload(lead[0], lead[2], "(max-width: 820px) 100vw, 780px"), og_type="article",
                     images=[lead[0]] + [BY_SLUG[s]["_img"][0][0] for s in slugs]))


def build_holiday():
    h = HOLIDAY
    if TODAY > h["until"]:   # over: the film goes, and links shared before lead to the films page
        (OUT / "video" / Path(h["video"]).name).unlink(missing_ok=True)
        write(f"/{h['slug']}/", f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{SITE} | Our films</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{DOMAIN}/films/"><meta http-equiv="refresh" content="0; url=/films/"></head>
<body><p><a href="/films/">Our films</a></p></body></html>
""")
        return
    poster = make_image(SRC / h["poster"], "holiday-2026")
    vid = OUT / "video" / Path(h["video"]).name
    vid.parent.mkdir(exist_ok=True)
    if not vid.exists() or vid.stat().st_size != (SRC / h["video"]).stat().st_size:
        shutil.copy(SRC / h["video"], vid)
    trail = [("Home", "/"), (h["h1"], f"/{h['slug']}/")]
    body = f"""
{crumbs_html(trail)}
<article class="wrap article" data-gone="{h["until"]}">
  <h1>{e(h["h1"])}</h1>
  <p class="byline">By Main Street Wonders · <time datetime="{h["date"]}">{date.fromisoformat(h["date"]).strftime("%-d %B %Y")}</time></p>
  <figure class="article-lead article-video">
    <video controls playsinline preload="metadata" poster="/img/holiday-2026-1200.webp" aria-label="{e(h["video_alt"])}" data-umami-event="Holiday film play">
      <source src="/video/{vid.name}" type="video/mp4">
    </video>
  </figure>
  {blocks_html(h["body"])}
</article>
{CTA}"""
    slugs = [b[1] for b in h["body"] if b[0] == "product" and b[1] in BY_SLUG]
    jsonld = [
        {"@context": "https://schema.org", "@type": "VideoObject", "name": h["title"], "description": h["meta"],
         "thumbnailUrl": [f"{DOMAIN}/img/holiday-2026.jpg"], "uploadDate": h["date"], "duration": "PT32S",
         "contentUrl": f"{DOMAIN}/video/{vid.name}", "embedUrl": f"{DOMAIN}/{h['slug']}/",
         "publisher": {"@id": DOMAIN + "/#org", "@type": "Organization", "name": SITE}},
        crumbs_ld(trail),
    ]
    path = f"/{h['slug']}/"
    write(path, page(path, f'{h["title"]} | {SITE}', h["meta"], body, "/img/holiday-2026.jpg", jsonld, og_type="article",
                     images=["holiday-2026"] + [BY_SLUG[s]["_img"][0][0] for s in slugs]))


# ---------------------------------------------------------------- films
def when(start=None, until=None):
    """Attributes for something that shows from / until a date. site.js applies the same rule on the visitor's own date."""
    off = (start and TODAY < start) or (until and TODAY > until)
    return (f' data-from="{start}"' if start else "") + (f' data-until="{until}"' if until else "") + (" hidden" if off else "")


def film_files(f):
    """Films and covers into docs: wide for computers, upright for phones, and a 4:5 cut of the upright cover."""
    f["_img"] = make_image(SRC / f'raw/films/{f["slug"]}.jpg', f'film-{f["slug"]}')
    tall, cut = (OUT / f'img/film-{f["slug"]}-{n}.webp' for n in ("upright", "phone"))
    if not (tall.exists() and cut.exists()):
        im = Image.open(SRC / f'raw/films/{f["slug"]}-upright.jpg').convert("RGB")
        im.resize((900, 1600), Image.LANCZOS).save(tall, "WEBP", quality=84, method=6)
        im.crop((0, f["crop"], 1080, f["crop"] + 1350)).resize((900, 1125), Image.LANCZOS).save(cut, "WEBP", quality=84, method=6)
    (OUT / "video").mkdir(exist_ok=True)
    for n in (f'{f["slug"]}.mp4', f'{f["slug"]}-upright.mp4'):
        a, b = SRC / "raw/films" / n, OUT / "video" / n
        if not b.exists() or b.stat().st_size != a.stat().st_size:
            shutil.copy(a, b)


def film_poster(f, label="Watch the film", sizes="(max-width: 1212px) 100vw, 1180px"):
    """The titled cover with a play button. The film itself is only fetched when somebody presses it (site.js).
    A button and not a link: Umami follows links with an event on them, which would leave the page."""
    return f"""<button type="button" class="film-poster" data-film="{f["slug"]}" data-umami-event="Film play" data-umami-event-product="{e(f["title"])}" aria-label="Watch the film {e(f["title"])}">
  <picture><source media="(max-width: 640px)" srcset="/img/film-{f["slug"]}-phone.webp" width="900" height="1125">
  {picture(f'film-{f["slug"]}', "", f["_img"], sizes)}</picture>
  <span class="film-play"><svg viewBox="0 0 18 20" aria-hidden="true"><path d="M0 0l18 10L0 20z" fill="currentColor"/></svg>{label}</span>
</button>"""


def films_home():
    """Under the last product: the newest film on its days, then a different one every day (site.js)."""
    if not FILMS:
        return ""
    live = [f for f in FILMS if f["date"] <= TODAY] or FILMS[:1]
    days = "".join(f"""
    <div class="film-day" data-date="{f["date"]}"{"" if f is live[-1] else " hidden"}>
      <p class="film-line">{e(f["line"])} {f["length"]}, with sound.</p>
      {film_poster(f)}
    </div>""" for f in FILMS)
    last = date.fromisoformat(FILM_DATES[-1])
    return f"""
<section class="collection films-home" aria-labelledby="h-films" data-rotate="{ROTATE_FROM}" data-films="{len(FILM_DATES)}"{when(FILM_DATES[0])}>
  <div class="wrap">
    <h2 id="h-films">Our films</h2>{days}
    <div class="film-invite">
      <p><span{when(until=(last - timedelta(days=1)).isoformat())}>We're bringing out a new film every three days until {last.strftime("%-d %B")}.</span><span{when(FILM_DATES[-1])}>There are four of them, about one family and the parks they brought home.</span></p>
      <a class="btn btn-outline" href="/films/">Visit our films page</a>
    </div>
  </div>
</section>"""


def films_product(p):
    return "".join(f"""
<section class="collection film-product" aria-labelledby="h-film"{when(f["date"])}>
  <div class="wrap">
    <div class="section-head">
      <h2 id="h-film">The film behind the {f["thing"]}</h2>
      <p>{e(f["line"])} {f["length"]}, with sound.</p>
    </div>
    {film_poster(f)}
    <div class="film-invite"><a class="btn btn-outline" href="/films/">See all our films</a></div>
  </div>
</section>""" for f in FILMS if f["product"] == p["slug"])


def build_films():
    trail = [("Home", "/"), ("Films", "/films/")]
    live = [f for f in FILMS if f["date"] <= TODAY]
    cells = "".join(f"""
  <div class="film{" is-wide" if live and f is live[-1] and len(live) % 2 else ""}"{when(f["date"])}>
    {film_poster(f, "Play")}
    <h2><a href="/films/{f["slug"]}/">{e(f["title"])}</a></h2>
    <p>{e(f["line"])}</p>
    {f'<p><a class="more-link" href="/{f["product"]}/">{e(BY_SLUG[f["product"]]["name"])} →</a></p>' if f["product"] in BY_SLUG else ""}
  </div>""" for f in FILMS)
    nxt = "".join(f'<span{when(a, (date.fromisoformat(b) - timedelta(days=1)).isoformat())}> The next one comes on {date.fromisoformat(b).strftime("%A %-d %B")}.</span>'
                  for a, b in zip(FILM_DATES, FILM_DATES[1:]))
    hp = make_image(SRC / HOLIDAY["poster"], "holiday-2026")
    xmas = "" if TODAY > HOLIDAY["until"] else f"""
<section class="wrap films-more" aria-labelledby="h-xmas"{when(until=HOLIDAY["until"])}>
  <h2 id="h-xmas">Our Christmas film</h2>
  <a class="guide-card holiday-card" href="/{HOLIDAY["slug"]}/">
    {picture("holiday-2026", "", hp, "(max-width: 1212px) 100vw, 1180px")}
    <span class="guide-card-text"><span class="guide-card-title">Four gifts under the tree</span>
    <span>Watch the film →</span></span>
  </a>
</section>"""
    body = f"""
{crumbs_html(trail)}
<section class="cat-head">
  <h1>Our films</h1>
  <p>Four short films about one family and the parks they brought home. Each is about a minute long and best with sound.{nxt}</p>
</section>
<div class="wrap films">{cells}
</div>
{xmas}
{CTA}"""
    write("/films/", page("/films/", "Our films", "Four short films about one family and the parks they brought home, from the makers of Main Street Wonders in Lisbon.",
                          body, f'/img/film-{live[-1]["slug"]}.jpg' if live else "/img/holiday-2026.jpg", [crumbs_ld(trail)],
                          images=[f'film-{f["slug"]}' for f in live]))
    for f in FILMS:
        build_film(f, f in live)


def build_film(f, live):
    """A page of its own per film: Google only shows a video in its results from a page like this."""
    path = f'/films/{f["slug"]}/'
    trail = [("Home", "/"), ("Films", "/films/"), (f["title"], path)]
    d = date.fromisoformat(f["date"])
    others = "".join(f'<li{when(o["date"])}><a href="/films/{o["slug"]}/">{e(o["title"])}</a></li>' for o in FILMS if o is not f)
    body = f"""
{crumbs_html(trail)}
<article class="wrap article film-page">
  <h1>{e(f["title"])}</h1>
  <p class="byline">A film by Main Street Wonders · <time datetime="{f["date"]}">{d.strftime("%-d %B %Y")}</time> · {f["length"]}, with sound</p>
  <video class="film-video" controls playsinline preload="none" src="/video/{f["slug"]}.mp4" poster="/img/film-{f["slug"]}-1800.webp" data-upright="/video/{f["slug"]}-upright.mp4" data-upright-poster="/img/film-{f["slug"]}-upright.webp" aria-label="{e(f["title"])}, a short film"></video>
  {blocks_html([("p", t) for t in f["body"]])}
  <h2>In the film</h2>
  {feature(f["product"], f["text"])}
  <h2>More films</h2>
  <ul class="inline-links">{others}<li><a href="/films/">All our films</a></li></ul>
</article>
{CTA}"""
    ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": f["seo"], "description": " ".join(f["body"]),
          "thumbnailUrl": [f'{DOMAIN}/img/film-{f["slug"]}.jpg'], "uploadDate": f'{f["date"]}T00:00:00+00:00', "duration": f'PT{f["seconds"]}S',
          "contentUrl": f'{DOMAIN}/video/{f["slug"]}.mp4', "publisher": {"@id": DOMAIN + "/#org", "@type": "Organization", "name": SITE}}
    write(path, page(path, f["seo"], f["body"][0], body, f'/img/film-{f["slug"]}.jpg', [ld, crumbs_ld(trail)],
                     extra_head="" if live else '<meta name="robots" content="noindex">\n', og_type="video.other", images=[f'film-{f["slug"]}']))
    if not live:
        PAGES.pop()   # not in the sitemap before its day


# ---------------------------------------------------------------- about
def build_about():
    trail = [("Home", "/"), ("About", "/about/")]
    body = f"""
{crumbs_html(trail)}
<article class="wrap article">
  <h1>{e(ABOUT["h1"])}</h1>
  {blocks_html(ABOUT["body"])}
  <h2>Find us</h2>
  <ul class="inline-links">
    <li><a href="{SHOP_URL}" rel="noopener" data-umami-event="Etsy shop">Our Etsy shop</a></li>
    <li><a href="{INSTAGRAM}" rel="noopener" data-umami-event="Instagram">@mainstreetwonders on Instagram</a></li>
    {"".join(f'<li><a href="/{c["slug"]}/">{e(c["h1"])}</a></li>' for c in CATEGORIES)}
  </ul>
</article>
{CTA}"""
    jsonld = [{"@context": "https://schema.org", "@type": "AboutPage", "name": ABOUT["h1"], "url": DOMAIN + "/about/",
               "mainEntity": ORG}, crumbs_ld(trail)]
    write("/about/", page("/about/", ABOUT["title"], ABOUT["meta"], body, "/img/logo-512.png", jsonld))


# ---------------------------------------------------------------- extras
def build_extras():
    logo = Image.open(SRC / "raw/shop-icon.jpg").convert("RGB")      # full wordmark: Google's organisation logo
    icon = Image.open(SRC / "raw/favicon-w.png").convert("RGB")      # the logo's own W on the brand red: tabs, phones
    for src, s, name in ((logo, 512, "img/logo-512.png"), (icon, 180, "apple-touch-icon.png"), (icon, 96, "favicon.png")):
        if not (OUT / name).exists():   # written once; re-encoding on another Pillow version only churns bytes
            src.resize((s, s), Image.LANCZOS).save(OUT / name, optimize=True)
    if not (OUT / "favicon.ico").exists():
        icon.save(OUT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    (OUT / "CNAME").write_text("mainstreetwonders.com")
    (OUT / ".nojekyll").write_text("")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")

    body = f"""
<section class="notfound wrap">
  <h1>This path leads off the map</h1>
  <p>The page you were looking for isn't here. Head back to Main Street:</p>
  <div class="hero-ctas"><a class="btn btn-red" href="/">Back to the shop</a>
  <a class="btn btn-outline" href="{SHOP_URL}" rel="noopener" data-umami-event="Etsy shop">Etsy shop ↗</a></div>
</section>"""
    (OUT / "404.html").write_text(page("/404.html", f"Page not found | {SITE}", "Page not found.", body,
                                       "/img/logo-512.png", [], '<meta name="robots" content="noindex">\n'))
    PAGES.pop()  # keep the 404 out of the sitemap


def build_sitemap():
    rows = []
    for path, imgs in PAGES:
        im = "".join(f"<image:image><image:loc>{DOMAIN}/img/{s}.jpg</image:loc></image:image>" for s in dict.fromkeys(imgs))
        rows.append(f"<url><loc>{DOMAIN}{path}</loc><lastmod>{TODAY}</lastmod>{im}</url>")
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "\n".join(rows) + "\n</urlset>\n")

    # llms.txt: a plain summary for AI search tools
    lines = [f"# {SITE}", "", "> Disney park inspired lamps, coasters and 3D printed park maps, designed and handmade in "
             "Lisbon, Portugal. Sold through Etsy; ships to EU countries. Unofficial fan-made designs.", "", "## Products", ""]
    lines += [f"- [{p['name']}]({DOMAIN}/{p['slug']}/): {p['short']} {'from ' if p['price_note'] else ''}€{p['price']}"
              for p in PRODUCTS]
    lines += ["", "## Guides", ""] + [f"- [{g['h1']}]({DOMAIN}/{g['slug']}/): {g['meta']}" for g in GUIDES]
    lines += ["", "## Shop", "", f"- Etsy: {ETSY_SHOP}", f"- Instagram: {INSTAGRAM}", f"- About: {DOMAIN}/about/", ""]
    (OUT / "llms.txt").write_text("\n".join(lines))


def check_output():
    """Refuse to publish double-escaped text (e.g. Etsy's &#39; showing up as literal "&#39;" on a page)."""
    import re
    bad = []
    for f in OUT.rglob("*.html"):
        for m in re.finditer(r"&amp;(#\d+|#x[0-9a-fA-F]+|[a-zA-Z]+);", f.read_text()):
            bad.append(f"{f.relative_to(OUT)}: …{m.string[max(0, m.start() - 40):m.end() + 20]}…")
        if "{price:" in f.read_text():
            bad.append(f"{f.relative_to(OUT)}: unfilled {{price:...}} placeholder")
    if bad:
        sys.exit("Double-escaped text or placeholders in the built pages, not publishing:\n" + "\n".join(bad[:20]))


def main():
    OUT.mkdir(exist_ok=True)
    for d in [*EXTRA.values(), *CATEGORIES]:   # descriptions say the live Etsy price, never a typed-in one
        if d.get("meta"):
            d["meta"] = with_prices(d["meta"])
    for p in PRODUCTS:
        p["_img"] = [(f'{p["slug"]}-{i}', alt, make_image(Path(src), f'{p["slug"]}-{i}'))
                     for i, (src, alt, _render) in enumerate(p["images"], 1)]
    shutil.copytree(SRC / "fonts", OUT / "fonts", dirs_exist_ok=True)
    shutil.copy(SRC / "styles.css", OUT / "styles.css")
    shutil.copy(SRC / "site.js", OUT / "site.js")
    for f in FILMS:
        film_files(f)
    build_home()
    for p in PRODUCTS:
        build_product(p)
    for c in CATEGORIES:
        build_category(c)
    for g in GUIDES:
        build_guide(g)
    build_holiday()
    build_films()
    build_about()
    build_extras()
    build_sitemap()
    derived = [p["name"] for p in PRODUCTS if int(p["etsy"].split("/listing/")[1].split("/")[0]) not in SHARE_LINKS]
    if derived:
        print("Share & Save link built from the pattern (not copied from Etsy) for:", ", ".join(derived))
    # remove pages of products that have left Etsy
    live = {path.strip("/") for path, _ in PAGES} | {HOLIDAY["slug"]}
    for d in OUT.iterdir():
        if d.is_dir() and (d / "index.html").exists() and d.name not in live:
            shutil.rmtree(d)
            print("removed page:", d.name)
    stale = OUT / "img/logo-96.png"
    stale.unlink(missing_ok=True)
    n = sum(1 for _ in OUT.rglob("*") if _.is_file())
    size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file()) / 1e6
    check_output()
    print(f"built {OUT} — {len(PAGES)} pages, {n} files, {size:.1f} MB")


if __name__ == "__main__":
    main()
