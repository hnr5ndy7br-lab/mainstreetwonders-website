# mainstreetwonders.com

Static site for Main Street Wonders. Every product links straight to its Etsy listing.

- `src/products.py` — the catalogue: names, prices, Etsy links, photos, copy.
- `src/content.py` — SEO copy: product specs and FAQs, category pages, gift guides, About.
- `src/build.py` — builds the site into `docs/` (GitHub Pages serves that folder).

Update the site:

```bash
cd src && python3 build.py && cd .. && git add -A && git commit -m "Update site" && git push
```

Source photos for the lamps and Park Atlas are read from the Mac (paths in `products.py`); the rest are in `src/raw/`.

## Daily Etsy sync

`.github/workflows/etsy-sync.yml` runs every morning (and on demand from the Actions tab → Etsy sync → Run workflow):

1. `src/etsy_sync.py` reads active listings, sold-out listings and reviews from the Etsy Open API into `src/etsy.json`.
2. `src/build.py` merges it in: live prices; sold-out products stay with a "Sold out" label; deactivated, expired or
   deleted listings are removed; new listings get a page built from their Etsy title, description and photos; new
   4–5 star reviews appear on the home page.
3. If anything changed, the job commits and GitHub Pages republishes.

Secrets (repo Settings → Secrets and variables → Actions): `ETSY_KEYSTRING`, `ETSY_SHARED_SECRET`.

Hand-written copy in `products.py` / `content.py` always wins over Etsy text for products listed there.
