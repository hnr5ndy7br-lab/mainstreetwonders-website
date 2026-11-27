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
