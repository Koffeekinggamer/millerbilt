# MillerBilt Cabinetry

Static marketing site for MillerBilt Cabinetry. Custom Amish-made cabinets, with showrooms in Landrum and Charleston, South Carolina.

The homepage is `index.html` at the repository root, with `css/`, `js/`, `images/`, and `fonts/`. Location and service-area pages live in directories such as `landrum-sc/` and `areas-we-serve/`. Fraunces and Outfit are self-hosted in `fonts/` (copies of the Google Fonts files, SIL Open Font License); the `@font-face` rules are inline in each page `<head>`.

## GitHub Pages

Published from `main`, folder `/ (root)`, with custom domain `millerbilt.com`. The `CNAME` file at the repository root is `millerbilt.com`.

Live site: https://millerbilt.com/

The former preview URL, https://koffeekinggamer.github.io/millerbilt/, will redirect to the custom domain once GitHub Pages has that domain set.

Schedule buttons on the visit cards open that showroom’s booking page in a new tab. Landrum uses Michael Holladay’s Google Calendar link. Charleston uses Lauren Manzin’s Google Calendar link. This page does not collect its own form submissions.

On the homepage, the only place to set those links is the `BOOKING_URLS` object at the top of `js/main.js`. Location pages bake the same two URLs into their Schedule buttons so the links work without waiting for JavaScript. Keep those values in sync with `js/main.js` and `scripts/build_locations.py`:

- `LANDRUM_BOOKING_URL`: Michael Holladay's appointment schedule (michael@millerbilt.com): `https://calendar.app.google/vaJ4ZSxPxy5kznrv8`
- `CHARLESTON_BOOKING_URL`: Lauren Manzin's appointment schedule (lauren@millerbilt.com): `https://calendar.app.google/rnWxmnkiUnAPbouN6`

A `calendar.google.com` schedules link is embedded. A `calendar.app.google` link opens in a new tab. Until a value is a real booking link, the page asks the visitor to call that showroom.

Also at the root: `robots.txt` (allows search and AI crawlers and points at the sitemap), `sitemap.xml`, `llms.txt`, and `llms-full.txt`. Canonical, Open Graph, JSON-LD, and sitemap URLs use https://millerbilt.com/.

Location and service-area pages live in directories with `index.html` so GitHub Pages can serve clean URLs such as `/landrum-sc/` and `/areas-we-serve/`. Rebuild those pages with `python3 scripts/build_locations.py`. Check links, images, dashes, JSON-LD, and sitemap coverage with `python3 -m unittest tests.test_site`.

## Local preview

From the repository root:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000/
