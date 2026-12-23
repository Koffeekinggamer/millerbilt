#!/usr/bin/env python3
"""Generate MillerBilt location and service-area pages for GitHub Pages."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://millerbilt.com"
CACHE = "20261223-2"

LANDRUM = {
    "key": "landrum",
    "name": "MillerBilt Cabinetry, Landrum",
    "short": "Landrum",
    "place": "Inside Foothills Amish Furniture",
    "street": "106 E. Rutherford St",
    "city": "Landrum",
    "region": "SC",
    "postal": "29356",
    "phone_display": "(864) 457-1164",
    "phone_tel": "+18644571164",
    "phone_schema": "+1-864-457-1164",
    "hours": "Monday to Saturday, 10 a.m. to 5 p.m.",
    "hours_close": "17:00",
    "director": "Michael Holladay",
    "director_role": "Director of Cabinetry, Landrum",
    "booking": "https://calendar.app.google/vaJ4ZSxPxy5kznrv8",
    "maps": "https://www.google.com/maps/search/?api=1&query=106+E.+Rutherford+St,+Landrum,+SC+29356",
    "page": "/landrum-sc/",
    "hero": "faf-cabinetry-showroom.jpg",
}

CHARLESTON = {
    "key": "charleston",
    "name": "MillerBilt Cabinetry, Charleston",
    "short": "Charleston",
    "place": "Located independently inside Charleston Amish Furniture",
    "street": "1750 Sam Rittenberg Blvd",
    "city": "Charleston",
    "region": "SC",
    "postal": "29407",
    "phone_display": "(843) 371-4636",
    "phone_tel": "+18433714636",
    "phone_schema": "+1-843-371-4636",
    "hours": "Monday to Saturday, 10 a.m. to 6 p.m.",
    "hours_close": "18:00",
    "director": "Lauren Manzin",
    "director_role": "Director of Cabinetry, Charleston",
    "booking": "https://calendar.app.google/rnWxmnkiUnAPbouN6",
    "maps": "https://www.google.com/maps/search/?api=1&query=1750+Sam+Rittenberg+Blvd,+Charleston,+SC+29407",
    "page": "/charleston-sc/",
    "hero": "faf-cabinetry-charleston.jpg",
}

IMAGES = {
    "faf-cabinetry-showroom.jpg": {
        "alt": "The Landrum showroom kitchen: sage green cabinets, a dark patterned tin ceiling, brass pendant lights, and a wood island with three stools, inside Foothills Amish Furniture.",
        "w": 1024,
        "h": 683,
        "caption": "Landrum showroom, inside Foothills Amish Furniture",
    },
    "landrum-showroom-0241.jpg": {
        "alt": "Landrum showroom. Long green range wall with integrated refrigerator and glass-front uppers.",
        "w": 2200,
        "h": 1467,
        "caption": "Landrum showroom range wall",
    },
    "landrum-showroom-0236.jpg": {
        "alt": "Landrum showroom. Front view of wood-paneled island, counter stools and green range cabinetry.",
        "w": 1466,
        "h": 2200,
        "caption": "Landrum showroom island",
    },
    "landrum-showroom-0237.jpg": {
        "alt": "Landrum showroom. Side view along green base and wall cabinets beneath a black curved hood.",
        "w": 1466,
        "h": 2200,
        "caption": "Landrum showroom cabinet run",
    },
    "landrum-showroom-0234.jpg": {
        "alt": "Landrum showroom. Green tall cabinets and integrated appliances behind a dark-topped island.",
        "w": 1466,
        "h": 2200,
        "caption": "Landrum showroom tall cabinets",
    },
    "landrum-showroom-0232.jpg": {
        "alt": "Landrum showroom. Wood-paneled island with a row of upholstered counter stools.",
        "w": 1466,
        "h": 2200,
        "caption": "Landrum showroom island seating",
    },
    "landrum-showroom-0229.jpg": {
        "alt": "Landrum showroom. Green tall pantry storage and drawers beside a glass-front wall cabinet.",
        "w": 1466,
        "h": 2200,
        "caption": "Landrum showroom pantry storage",
    },
    "landrum-showroom-0238.jpg": {
        "alt": "Landrum showroom. Close view of a black-and-brass hood and green glass-front upper cabinets.",
        "w": 2200,
        "h": 1467,
        "caption": "Landrum showroom hood detail",
    },
    "faf-cabinetry-charleston.jpg": {
        "alt": "The Charleston showroom kitchen: white cabinets, brass hardware, a metal range hood with brass straps, and a blue-gray island, inside Charleston Amish Furniture.",
        "w": 1400,
        "h": 1085,
        "caption": "Charleston showroom kitchen",
    },
    "charleston-showroom-0021.jpg": {
        "alt": "Charleston showroom. Blue island with waterfall butcher-block end beside the white range wall.",
        "w": 2200,
        "h": 1466,
        "caption": "Charleston showroom island",
    },
    "charleston-showroom-0009.jpg": {
        "alt": "Charleston showroom. Angled view of blue island, range wall, glass-front uppers and brass hardware.",
        "w": 1466,
        "h": 2200,
        "caption": "Charleston showroom range wall",
    },
    "charleston-showroom-0067.jpg": {
        "alt": "Charleston showroom. Apron-front white sink with brass faucet and white perimeter cabinetry.",
        "w": 1466,
        "h": 2200,
        "caption": "Charleston showroom sink wall",
    },
    "charleston-showroom-0005.jpg": {
        "alt": "Charleston showroom. End view of blue island with white perimeter cabinets and tall integrated storage.",
        "w": 1466,
        "h": 2200,
        "caption": "Charleston showroom storage wall",
    },
    "charleston-showroom-0064.jpg": {
        "alt": "Charleston showroom. Portrait view of white range cabinetry, metal hood and blue island.",
        "w": 1466,
        "h": 2200,
        "caption": "Charleston showroom hood and island",
    },
    "snowy-egret-0133.jpg": {
        "alt": "Snowy Egret. Wide view of marble island, green kitchen cabinetry and black curved hood.",
        "w": 2200,
        "h": 1466,
        "caption": "Snowy Egret kitchen, Kiawah",
    },
    "snowy-egret-0105.jpg": {
        "alt": "Snowy Egret. Green kitchen with marble island, brass pendants and black-and-brass range hood.",
        "w": 2200,
        "h": 1466,
        "caption": "Snowy Egret range wall, Kiawah",
    },
    "snowy-egret-0092.jpg": {
        "alt": "Snowy Egret. Long green kitchen with a central wood table, marble island and glazed cabinets.",
        "w": 2200,
        "h": 1466,
        "caption": "Snowy Egret kitchen length, Kiawah",
    },
    "snowy-egret-0137.jpg": {
        "alt": "Snowy Egret. Blue double vanity beneath two brass mirrors and floral wallpaper.",
        "w": 2200,
        "h": 1466,
        "caption": "Snowy Egret bath, Kiawah",
    },
    "snowy-egret-0134.jpg": {
        "alt": "Snowy Egret. Blue laundry cabinets beside a stacked washer and dryer.",
        "w": 1466,
        "h": 2200,
        "caption": "Snowy Egret laundry, Kiawah",
    },
    "snowy-egret-0144.jpg": {
        "alt": "Snowy Egret. Green plate-display shelving above cane-front lower cabinets.",
        "w": 1466,
        "h": 2200,
        "caption": "Snowy Egret built-ins, Kiawah",
    },
    "snowy-egret-0135.jpg": {
        "alt": "Snowy Egret. Covered outdoor kitchen with wood base cabinets, stainless grill and metal hood.",
        "w": 1466,
        "h": 2200,
        "caption": "Snowy Egret outdoor grill, Kiawah",
    },
    "snowy-egret-0084.jpg": {
        "alt": "Snowy Egret. White paneled media wall with built-in base cabinets beneath a television.",
        "w": 2200,
        "h": 1466,
        "caption": "Snowy Egret media wall, Kiawah",
    },
    "hobcaw-0214.jpg": {
        "alt": "Hobcaw. Centered kitchen view with ribbed wood island, white drawers and black globe pendant lights.",
        "w": 2200,
        "h": 1466,
        "caption": "Hobcaw kitchen",
    },
    "white-kitchen-0005.jpg": {
        "alt": "White kitchen with paneled island, brass lighting, glass-front upper cabinets and tall refrigerator storage.",
        "w": 2200,
        "h": 1466,
        "caption": "White kitchen cabinetry",
    },
    "faf-cabinetry-g08.jpg": {
        "alt": "A sage green kitchen with a white island, brass pendant lights, and a wood dining table in the foreground.",
        "w": 2800,
        "h": 1866,
        "caption": "Custom Amish kitchen cabinetry",
    },
    "Michael-782A7554-bBW_540x.jpg": {
        "alt": "Black and white portrait of Michael Holladay, director of cabinetry in Landrum, seated with his hands clasped.",
        "w": 540,
        "h": 810,
        "caption": "Michael Holladay",
    },
    "lauren-manzin_540x.jpg": {
        "alt": "Black and white portrait of Lauren Manzin, director of cabinetry in Charleston, seated on a stool.",
        "w": 540,
        "h": 756,
        "caption": "Lauren Manzin",
    },
}

LANDRUM_AREAS = [
    ("/greenville-sc/", "Greenville, SC"),
    ("/spartanburg-sc/", "Spartanburg, SC"),
    ("/asheville-nc/", "Asheville, NC"),
    ("/hendersonville-nc/", "Hendersonville, NC"),
    ("/tryon-nc/", "Tryon, NC"),
    ("/lake-lure-nc/", "Lake Lure and The Cliffs"),
]
CHARLESTON_AREAS = [
    ("/mount-pleasant-sc/", "Mount Pleasant, SC"),
    ("/kiawah-island-sc/", "Kiawah Island, SC"),
    ("/daniel-island-sc/", "Daniel Island, SC"),
    ("/sullivans-island-sc/", "Sullivan's Island and Isle of Palms"),
    ("/summerville-sc/", "Summerville, SC"),
]


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def resp_widths(stem: str) -> list[int]:
    widths = []
    for path in (ROOT / "images" / "resp").glob(f"{stem}-*.avif"):
        match = re.search(r"-(\d+)\.avif$", path.name)
        if match:
            widths.append(int(match.group(1)))
    return sorted(set(widths))


def picture(filename: str, prefix: str, sizes: str, eager: bool = False) -> str:
    meta = IMAGES[filename]
    stem = filename.rsplit(".", 1)[0]
    widths = resp_widths(stem)
    loading = "" if eager else ' loading="lazy" decoding="async"'
    fetch = ' fetchpriority="high"' if eager else ""
    img = (
        f'<img src="{prefix}images/{filename}" alt="{esc(meta["alt"])}" '
        f'width="{meta["w"]}" height="{meta["h"]}"{loading}{fetch}>'
    )
    if not widths:
        return img
    avif = ", ".join(f"{prefix}images/resp/{stem}-{w}.avif {w}w" for w in widths)
    webp = ", ".join(f"{prefix}images/resp/{stem}-{w}.webp {w}w" for w in widths)
    return (
        "<picture>"
        f'<source type="image/avif" srcset="{avif}" sizes="{sizes}">'
        f'<source type="image/webp" srcset="{webp}" sizes="{sizes}">'
        f"{img}</picture>"
    )


def font_css(prefix: str) -> str:
    return f"""    /* Fraunces and Outfit (SIL Open Font License), self-hosted copies of the Google Fonts files */
    @font-face {{ font-family: 'Fraunces'; font-style: normal; font-weight: 300 600; font-display: swap; src: url({prefix}fonts/fraunces-vietnamese.woff2) format('woff2'); unicode-range: U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB; }}
    @font-face {{ font-family: 'Fraunces'; font-style: normal; font-weight: 300 600; font-display: swap; src: url({prefix}fonts/fraunces-latin-ext.woff2) format('woff2'); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF; }}
    @font-face {{ font-family: 'Fraunces'; font-style: normal; font-weight: 300 600; font-display: swap; src: url({prefix}fonts/fraunces-latin.woff2) format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }}
    @font-face {{ font-family: 'Outfit'; font-style: normal; font-weight: 300 600; font-display: swap; src: url({prefix}fonts/outfit-latin-ext.woff2) format('woff2'); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF; }}
    @font-face {{ font-family: 'Outfit'; font-style: normal; font-weight: 300 600; font-display: swap; src: url({prefix}fonts/outfit-latin.woff2) format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }}"""


def header(prefix: str) -> str:
    return f"""  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="/">
        <picture>
          <source type="image/avif" srcset="{prefix}images/resp/logo-mark-120.avif 85w" sizes="42px">
          <source type="image/webp" srcset="{prefix}images/resp/logo-mark-120.webp 85w" sizes="42px">
          <img class="brand-mark" src="{prefix}images/logo-mark-120.png" alt="MillerBilt Cabinetry logo" width="85" height="120">
        </picture>
        <picture>
          <source type="image/avif" srcset="{prefix}images/resp/logo-wordmark-480.avif 480w, {prefix}images/resp/logo-wordmark-593.avif 593w" sizes="180px">
          <source type="image/webp" srcset="{prefix}images/resp/logo-wordmark-480.webp 480w, {prefix}images/resp/logo-wordmark-593.webp 593w" sizes="180px">
          <img class="brand-word" src="{prefix}images/logo-wordmark.png" alt="MillerBilt Cabinetry" width="593" height="205">
        </picture>
      </a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
        <span class="menu-open">Menu</span>
        <span class="menu-close">Close</span>
      </button>
      <nav class="site-nav" id="site-nav" aria-label="Primary">
        <a href="/">Home</a>
        <a href="/#work">Work</a>
        <a href="/areas-we-serve/">Areas</a>
        <a href="/landrum-sc/">Landrum</a>
        <a href="/charleston-sc/">Charleston</a>
        <a class="nav-cta" href="#visit">Schedule</a>
      </nav>
    </div>
  </header>"""


def footer(prefix: str) -> str:
    return f"""  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div class="footer-brand">
        <picture>
          <source type="image/avif" srcset="{prefix}images/resp/logo-wordmark-480.avif 480w, {prefix}images/resp/logo-wordmark-593.avif 593w" sizes="180px">
          <source type="image/webp" srcset="{prefix}images/resp/logo-wordmark-480.webp 480w, {prefix}images/resp/logo-wordmark-593.webp 593w" sizes="180px">
          <img src="{prefix}images/logo-wordmark.png" alt="MillerBilt Cabinetry" width="593" height="205" loading="lazy" decoding="async">
        </picture>
        <p>Full custom Amish-made cabinetry for homes and workplaces, from Kiawah to Asheville.</p>
        <p><a href="/areas-we-serve/">Areas we serve</a></p>
      </div>
      <div>
        <h2><a href="/landrum-sc/">Landrum</a></h2>
        <p>Inside Foothills Amish Furniture</p>
        <address>
          106 E. Rutherford St<br>
          Landrum, SC 29356
        </address>
        <p class="hours" data-showroom-hours="landrum">Monday to Saturday, 10 a.m. to 5 p.m.<br>Sunday closed</p>
        <p><a href="tel:+18644571164">(864) 457-1164</a></p>
        <p><a href="{LANDRUM["booking"]}" data-book="landrum" target="_blank" rel="noopener noreferrer">Schedule in Landrum</a></p>
      </div>
      <div>
        <h2><a href="/charleston-sc/">Charleston</a></h2>
        <p>Independently inside Charleston Amish Furniture</p>
        <address>
          1750 Sam Rittenberg Blvd<br>
          Charleston, SC 29407
        </address>
        <p class="hours" data-showroom-hours="charleston">Monday to Saturday, 10 a.m. to 6 p.m.<br>Sunday closed</p>
        <p><a href="tel:+18433714636">(843) 371-4636</a></p>
        <p><a href="{CHARLESTON["booking"]}" data-book="charleston" target="_blank" rel="noopener noreferrer">Schedule in Charleston</a></p>
      </div>
    </div>
    <div class="wrap footer-base">
      <p>© 2026 MillerBilt Cabinetry. Meetings by appointment.</p>
      <p><a href="#top">Back to top</a></p>
    </div>
  </footer>"""


def crumbs(items: list[tuple[str, str]]) -> str:
    parts = []
    for index, (href, label) in enumerate(items):
        if index == len(items) - 1:
            parts.append(f'<li aria-current="page">{esc(label)}</li>')
        else:
            parts.append(f'<li><a href="{href}">{esc(label)}</a></li>')
    return (
        '<nav class="crumbs wrap" aria-label="Breadcrumb">'
        f'<ol class="breadcrumb">{"".join(parts)}</ol></nav>'
    )


def faq_html(faqs: list[tuple[str, str]]) -> str:
    blocks = []
    for question, answer in faqs:
        blocks.append(
            "<details class=\"faq-item\">"
            f"<summary>{esc(question)}</summary>"
            f"<p>{esc(answer)}</p>"
            "</details>"
        )
    return (
        '<section class="section" id="faq" aria-labelledby="faq-title">'
        '<div class="wrap">'
        '<header class="section-head" data-reveal>'
        '<p class="eyebrow">Questions</p>'
        '<h2 id="faq-title">Common questions.</h2>'
        "</header>"
        f'<div class="faq-list">{"".join(blocks)}</div>'
        "</div></section>"
    )


def visit_html(showroom: dict, prefix: str) -> str:
    other = CHARLESTON if showroom["key"] == "landrum" else LANDRUM
    return f"""    <section class="section visit" id="visit" aria-labelledby="visit-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">Appointments</p>
          <h2 id="visit-title">Schedule a visit.</h2>
          <p class="lede">Meetings are by appointment. If you would rather talk first, call the showroom. Sunday is closed.</p>
        </header>
        <div class="book-grid">
          <article class="book-card" data-reveal>
            <h3>MillerBilt {esc(showroom["short"])}</h3>
            <p class="place">{esc(showroom["place"])}</p>
            <address>
              {esc(showroom["street"])}<br>
              {esc(showroom["city"])}, {esc(showroom["region"])} {esc(showroom["postal"])}
            </address>
            <p class="hours" data-showroom-hours="{showroom['key']}">{esc(showroom["hours"])}<br>Sunday closed. Meetings by appointment.</p>
            <a class="phone" href="tel:{showroom["phone_tel"]}">{esc(showroom["phone_display"])}</a>
            <a class="directions" href="{esc(showroom["maps"])}" target="_blank" rel="noopener noreferrer">Directions<span class="sr-only"> to the {esc(showroom["short"])} showroom (opens in a new tab)</span></a>
            <a class="btn" href="{showroom["booking"]}" data-book="{showroom["key"]}" target="_blank" rel="noopener noreferrer">Schedule with {esc(showroom["director"].split()[0])}</a>
          </article>
          <article class="book-card" data-reveal>
            <h3>MillerBilt {esc(other["short"])}</h3>
            <p class="place">{esc(other["place"])}</p>
            <address>
              {esc(other["street"])}<br>
              {esc(other["city"])}, {esc(other["region"])} {esc(other["postal"])}
            </address>
            <p class="hours" data-showroom-hours="{other['key']}">{esc(other["hours"])}<br>Sunday closed. Meetings by appointment.</p>
            <a class="phone" href="tel:{other["phone_tel"]}">{esc(other["phone_display"])}</a>
            <a class="btn" href="{other["page"]}">Visit the {esc(other["short"])} page</a>
          </article>
        </div>
      </div>
    </section>"""


def gallery_html(files: list[str], prefix: str, heading: str, intro: str) -> str:
    figures = []
    for index, filename in enumerate(files):
        meta = IMAGES[filename]
        wide = " plate-12" if index == 0 else " plate-6"
        figures.append(
            f'<figure class="plate{wide}">'
            f'<a class="plate-open" href="{prefix}images/{filename}">'
            f'{picture(filename, prefix, "(max-width: 1039px) calc(100vw - 2.4rem), 40rem")}'
            "</a>"
            f"<figcaption>{esc(meta['caption'])}</figcaption>"
            "</figure>"
        )
    return f"""    <section class="section" id="gallery" aria-labelledby="gallery-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">Photographs</p>
          <h2 id="gallery-title">{esc(heading)}</h2>
          <p class="lede">{esc(intro)}</p>
        </header>
        <div class="mosaic location-mosaic">{"".join(figures)}</div>
      </div>
    </section>"""


def schema_graph(page: dict) -> dict:
    url = f"{SITE}{page['path']}"
    crumbs = []
    for index, (href, label) in enumerate(page["crumbs"], start=1):
        crumbs.append(
            {
                "@type": "ListItem",
                "position": index,
                "name": label,
                "item": href if href.startswith("http") else f"{SITE}{href}",
            }
        )
    graph: list[dict] = [
        {
            "@type": "BreadcrumbList",
            "@id": f"{url}#breadcrumb",
            "itemListElement": crumbs,
        },
        {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": page["title"],
            "description": page["description"],
            "isPartOf": {"@id": f"{SITE}/#website"},
            "breadcrumb": {"@id": f"{url}#breadcrumb"},
        },
    ]
    showroom = page.get("showroom")
    if page["kind"] == "hub":
        graph.append(
            {
                "@type": ["HomeAndConstructionBusiness", "LocalBusiness"],
                "@id": f"{url}#business",
                "name": "MillerBilt Cabinetry",
                "url": url,
                "image": f"{SITE}/images/{page['hero']}",
                "areaServed": [
                    "Upstate South Carolina",
                    "Western North Carolina",
                    "Charleston, SC",
                    "The Lowcountry",
                ],
                "parentOrganization": {"@id": f"{SITE}/#organization"},
            }
        )
        graph.append(
            {
                "@type": "Service",
                "@id": f"{url}#service",
                "name": "Custom cabinetry in Landrum and Charleston",
                "provider": {"@id": f"{url}#business"},
                "areaServed": page.get("area_served", "From Kiawah to Asheville"),
                "description": page["description"],
            }
        )
    elif showroom:
        graph.append(
            {
                "@type": ["HomeAndConstructionBusiness", "LocalBusiness"],
                "@id": f"{url}#business",
                "name": showroom["name"] if page["kind"] == "showroom" else "MillerBilt Cabinetry",
                "url": url,
                "telephone": showroom["phone_schema"],
                "image": f"{SITE}/images/{page['hero']}",
                "address": {
                    "@type": "PostalAddress",
                    "streetAddress": showroom["street"],
                    "addressLocality": showroom["city"],
                    "addressRegion": showroom["region"],
                    "postalCode": showroom["postal"],
                    "addressCountry": "US",
                },
                "openingHoursSpecification": {
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": [
                        "Monday",
                        "Tuesday",
                        "Wednesday",
                        "Thursday",
                        "Friday",
                        "Saturday",
                    ],
                    "opens": "10:00",
                    "closes": showroom["hours_close"],
                },
                "areaServed": page.get("area_served", showroom["city"]),
                "parentOrganization": {"@id": f"{SITE}/#organization"},
                "potentialAction": {
                    "@type": "ReserveAction",
                    "name": f"Schedule with {showroom['director']}",
                    "target": showroom["booking"],
                },
            }
        )
        if page["kind"] != "hub":
            graph.append(
                {
                    "@type": "Service",
                    "@id": f"{url}#service",
                    "name": page.get("service_name", "Custom cabinetry"),
                    "serviceType": "Custom cabinet design, project management, and installation",
                    "provider": {"@id": f"{url}#business"},
                    "areaServed": page.get("area_served", showroom["city"]),
                    "description": page["description"],
                }
            )
    if page.get("faqs"):
        graph.append(
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": question,
                        "acceptedAnswer": {"@type": "Answer", "text": answer},
                    }
                    for question, answer in page["faqs"]
                ],
            }
        )
    return {"@context": "https://schema.org", "@graph": graph}


def render_page(page: dict) -> str:
    prefix = "../"
    hero = IMAGES[page["hero"]]
    sections = []
    for section in page.get("sections", []):
        paras = "".join(f"<p>{esc(p)}</p>" for p in section["paragraphs"])
        sections.append(
            f'<section class="section" aria-labelledby="{section["id"]}">'
            f'<div class="wrap local-copy" data-reveal>'
            f'<p class="eyebrow">{esc(section["eyebrow"])}</p>'
            f'<h2 id="{section["id"]}">{esc(section["heading"])}</h2>'
            f"{paras}</div></section>"
        )
    related = ""
    if page.get("related"):
        links = "".join(
            f'<li><a href="{href}">{esc(label)}</a></li>' for href, label in page["related"]
        )
        related = (
            '<section class="section flush-top" aria-labelledby="related-title">'
            '<div class="wrap"><header class="section-head" data-reveal>'
            '<p class="eyebrow">Nearby</p>'
            '<h2 id="related-title">Other pages in this region.</h2>'
            f'</header><ul class="area-links">{links}</ul></div></section>'
        )
    hub = page.get("hub_html", "")
    gallery = ""
    if page.get("gallery"):
        gallery = gallery_html(page["gallery"], prefix, page["gallery_heading"], page["gallery_intro"])
    faqs = faq_html(page["faqs"]) if page.get("faqs") else ""
    visit = visit_html(page["showroom"], prefix) if page.get("showroom") else hub_visit()
    json_ld = json.dumps(schema_graph(page), indent=2)
    og_image = f"{SITE}/images/{page['hero']}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page["title"])}</title>
  <meta name="description" content="{esc(page["description"])}">
  <meta name="theme-color" content="#f4efe6">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{SITE}{page["path"]}">
  <meta property="og:site_name" content="MillerBilt Cabinetry">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{esc(page["title"])}">
  <meta property="og:description" content="{esc(page["description"])}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{SITE}{page["path"]}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:image:alt" content="{esc(hero["alt"])}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(page["title"])}">
  <meta name="twitter:description" content="{esc(page["description"])}">
  <meta name="twitter:image" content="{og_image}">
  <meta name="twitter:image:alt" content="{esc(hero["alt"])}">
  <link rel="icon" href="{prefix}images/favicon-96.png" type="image/png" sizes="68x96">
  <link rel="preload" href="{prefix}fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{prefix}fonts/outfit-latin.woff2" as="font" type="font/woff2" crossorigin>
  <style>
{font_css(prefix)}
  </style>
  <link rel="stylesheet" href="{prefix}css/styles.css?v={CACHE}">
  <script src="{prefix}js/holiday.js?v={CACHE}"></script>
  <script src="{prefix}js/store-hours.js?v={CACHE}"></script>
  <script>document.documentElement.classList.add("js");</script>
  <script type="application/ld+json">
{json_ld}
  </script>
</head>
<body id="top">
  <a class="skip" href="#main">Skip to content</a>
  <div class="holiday-bar" data-holiday="bar">
    <svg class="holiday-sprig" viewBox="0 0 68 22" width="68" height="22" aria-hidden="true" focusable="false">
      <path d="M3 11.5h62" fill="none" stroke="currentColor" stroke-width="0.9" stroke-linecap="round"/>
      <path d="M12 11.5L8.2 5.2M12 11.5L8.6 17.6M20 11.5L16.4 4.6M20 11.5L16.8 18.2M28 11.5L24.6 4.2M28 11.5L25 18.4M36 11.5L32.8 4.4M36 11.5L33.2 18.2M44 11.5L41 5M44 11.5L41.4 17.8M52 11.5L49.4 5.6M52 11.5L49.8 17.4" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linecap="round"/>
      <path d="M16 11.5L13.4 7.4M16 11.5L13.6 15.6M24 11.5L21.6 7M24 11.5L21.8 16M32 11.5L29.8 7.1M32 11.5L30 15.8M40 11.5L37.8 7.3M40 11.5L38.2 15.6M48 11.5L46 7.8M48 11.5L46.2 15.2" fill="none" stroke="currentColor" stroke-width="0.9" stroke-linecap="round"/>
    </svg>
    <p>Season's Greetings from MillerBilt Cabinetry</p>
    <svg class="holiday-star" viewBox="0 0 20 20" width="13" height="13" aria-hidden="true" focusable="false">
      <path d="M10 1.6l1.7 6.1 6.1 1.7-6.1 1.7L10 17.2l-1.7-6.1L2.2 9.4l6.1-1.7L10 1.6z" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linejoin="round"/>
    </svg>
  </div>
{header(prefix)}
  <main id="main" tabindex="-1">
    {crumbs(page["crumbs"])}
    <section class="hero location-hero" aria-labelledby="hero-title">
      <div class="hero-copy" data-reveal>
        <p class="eyebrow">{esc(page["eyebrow"])}</p>
        <h1 id="hero-title">{esc(page["h1"])}</h1>
        <p class="lede">{esc(page["lede"])}</p>
        <div class="hero-actions">
          <a class="btn" href="{page["cta_href"]}"{page.get("cta_attrs", "")}>{esc(page["cta_label"])}</a>
          <a class="btn btn-ghost" href="#gallery">See photographs</a>
        </div>
      </div>
      <figure class="hero-figure" data-reveal>
        <div class="hero-frame">
          {picture(page["hero"], prefix, "(max-width: 1039px) 100vw, 60vw", eager=True)}
        </div>
        <figcaption>{esc(hero["caption"])}</figcaption>
      </figure>
    </section>
    {hub}
    {"".join(sections)}
    {gallery}
    {related}
    {faqs}
    {visit}
  </main>
{footer(prefix)}
  <dialog class="viewer" id="viewer" aria-label="Photograph">
    <div class="viewer-bar">
      <button class="viewer-close" type="button">Close</button>
    </div>
    <figure>
      <img alt="Photograph">
      <figcaption hidden></figcaption>
    </figure>
  </dialog>
  <script src="{prefix}js/main.js?v={CACHE}"></script>
</body>
</html>
"""


def hub_visit() -> str:
    return f"""    <section class="section visit" id="visit" aria-labelledby="visit-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">Appointments</p>
          <h2 id="visit-title">Choose a showroom.</h2>
          <p class="lede">Meetings are by appointment. Landrum serves Upstate South Carolina and Western North Carolina. Charleston serves Charleston and the Lowcountry.</p>
        </header>
        <div class="book-grid">
          <article class="book-card" data-reveal>
            <h3>MillerBilt Landrum</h3>
            <p class="place">Inside Foothills Amish Furniture</p>
            <address>106 E. Rutherford St<br>Landrum, SC 29356</address>
            <p class="hours" data-showroom-hours="landrum">Monday to Saturday, 10 a.m. to 5 p.m.<br>Sunday closed. Meetings by appointment.</p>
            <a class="phone" href="tel:+18644571164">(864) 457-1164</a>
            <a class="btn" href="{LANDRUM["booking"]}" data-book="landrum" target="_blank" rel="noopener noreferrer">Schedule in Landrum</a>
          </article>
          <article class="book-card" data-reveal>
            <h3>MillerBilt Charleston</h3>
            <p class="place">Located independently inside Charleston Amish Furniture</p>
            <address>1750 Sam Rittenberg Blvd<br>Charleston, SC 29407</address>
            <p class="hours" data-showroom-hours="charleston">Monday to Saturday, 10 a.m. to 6 p.m.<br>Sunday closed. Meetings by appointment.</p>
            <a class="phone" href="tel:+18433714636">(843) 371-4636</a>
            <a class="btn" href="{CHARLESTON["booking"]}" data-book="charleston" target="_blank" rel="noopener noreferrer">Schedule in Charleston</a>
          </article>
        </div>
      </div>
    </section>"""


def hub_html() -> str:
    landrum_links = "".join(f'<li><a href="{href}">{esc(label)}</a></li>' for href, label in LANDRUM_AREAS)
    charleston_links = "".join(
        f'<li><a href="{href}">{esc(label)}</a></li>' for href, label in CHARLESTON_AREAS
    )
    return f"""    <section class="section" id="regions" aria-labelledby="regions-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">Two showrooms</p>
          <h2 id="regions-title">Upstate and Western North Carolina, then Charleston and the Lowcountry.</h2>
          <p class="lede">MillerBilt meets clients in Landrum and in Charleston. Each showroom is the starting point for the towns around it.</p>
        </header>
        <div class="region-grid">
          <article class="region-card" data-reveal>
            <p class="eyebrow">Landrum showroom</p>
            <h3>Upstate SC and Western NC</h3>
            <p>The Landrum showroom sits inside Foothills Amish Furniture at 106 E. Rutherford St. Michael Holladay is Director of Cabinetry there. From Landrum, the team works with homes and workplaces across the Upstate and into Western North Carolina.</p>
            <p><a href="/landrum-sc/">Landrum showroom page</a></p>
            <ul class="area-links">{landrum_links}</ul>
          </article>
          <article class="region-card" data-reveal>
            <p class="eyebrow">Charleston showroom</p>
            <h3>Charleston and the Lowcountry</h3>
            <p>The Charleston showroom is located independently inside Charleston Amish Furniture at 1750 Sam Rittenberg Blvd. Lauren Manzin is Director of Cabinetry there. From Charleston, the team works with homes across the Lowcountry, including Kiawah Island.</p>
            <p><a href="/charleston-sc/">Charleston showroom page</a></p>
            <ul class="area-links">{charleston_links}</ul>
          </article>
        </div>
      </div>
    </section>"""


PROCESS = [
    "Measure and design: on-site measurements, layouts, and cabinet drawings so the work fits the room.",
    "Manage the project: one point of contact for timeline, scope, and permitting from order through delivery.",
    "Install: MillerBilt's own installers handle delivery and installation on site.",
]


def process_section() -> dict:
    return {
        "id": "process-title",
        "eyebrow": "Process",
        "heading": "From measure to install.",
        "paragraphs": PROCESS
        + [
            "The team helps clients choose among the Value, Signature, and Designer series in the showroom. Signature has an optional $2,000 hardware allowance. Designer has an optional $3,000 hardware allowance. Those allowances are not included in the cabinet price."
        ],
    }


def pages() -> list[dict]:
    landrum_faqs_base = [
        (
            "Where is the Landrum showroom?",
            "The Landrum showroom is inside Foothills Amish Furniture at 106 E. Rutherford St, Landrum, SC 29356.",
        ),
        (
            "Who do I meet in Landrum?",
            "Michael Holladay is Director of Cabinetry in Landrum. Meetings are by appointment.",
        ),
        (
            "How do I schedule in Landrum?",
            "Use Michael Holladay's booking page, or call (864) 457-1164. Sunday is closed.",
        ),
    ]
    charleston_faqs_base = [
        (
            "Where is the Charleston showroom?",
            "The Charleston showroom is located independently inside Charleston Amish Furniture at 1750 Sam Rittenberg Blvd, Charleston, SC 29407.",
        ),
        (
            "Who do I meet in Charleston?",
            "Lauren Manzin is Director of Cabinetry in Charleston. Meetings are by appointment.",
        ),
        (
            "How do I schedule in Charleston?",
            "Use Lauren Manzin's booking page, or call (843) 371-4636. Sunday is closed.",
        ),
    ]

    items: list[dict] = []

    items.append(
        {
            "kind": "hub",
            "path": "/areas-we-serve/",
            "title": "Areas we serve | MillerBilt Cabinetry in Landrum and Charleston",
            "description": "MillerBilt Cabinetry serves Upstate South Carolina and Western North Carolina from Landrum, and Charleston and the Lowcountry from Charleston.",
            "eyebrow": "Areas we serve",
            "h1": "Two showrooms, from the Upstate to the Lowcountry.",
            "lede": "Meet the cabinetry team in Landrum for Upstate South Carolina and Western North Carolina, or in Charleston for Charleston and the Lowcountry.",
            "hero": "faf-cabinetry-showroom.jpg",
            "cta_href": "#visit",
            "cta_label": "Schedule a visit",
            "crumbs": [("/", "Home"), ("/areas-we-serve/", "Areas we serve")],
            "hub_html": hub_html(),
            "sections": [
                {
                    "id": "how-title",
                    "eyebrow": "How to start",
                    "heading": "Start with the showroom that serves your town.",
                    "paragraphs": [
                        "MillerBilt builds full custom Amish-made cabinets for kitchens, the rest of the home, and workplaces. The same cabinetry team meets clients in Landrum and in Charleston.",
                        "If you live in Greenville, Spartanburg, Asheville, Hendersonville, Tryon, Lake Lure, or a Cliffs community, start with the Landrum showroom. If you live in Mount Pleasant, Kiawah Island, Daniel Island, Sullivan's Island, Isle of Palms, or Summerville, start with the Charleston showroom.",
                        "Each town page below is written for that place. The showroom pages carry the address, hours, phone, and booking link for that location.",
                    ],
                }
            ],
            "gallery": [
                "landrum-showroom-0241.jpg",
                "charleston-showroom-0021.jpg",
                "snowy-egret-0133.jpg",
            ],
            "gallery_heading": "Showrooms and installed work.",
            "gallery_intro": "Landrum and Charleston showroom kitchens, plus the Snowy Egret kitchen on Kiawah Island.",
            "showroom": None,
            "area_served": "From Kiawah to Asheville",
        }
    )

    items.append(
        {
            "kind": "showroom",
            "path": "/landrum-sc/",
            "title": "Landrum SC showroom | MillerBilt Cabinetry",
            "description": "Visit MillerBilt Cabinetry in Landrum, SC at 106 E. Rutherford St. Schedule with Michael Holladay for custom Amish cabinets across the Upstate and Western North Carolina.",
            "eyebrow": "Landrum showroom",
            "h1": "MillerBilt Cabinetry Landrum showroom.",
            "lede": "Inside Foothills Amish Furniture at 106 E. Rutherford St, Landrum, SC. Meetings by appointment with Michael Holladay.",
            "hero": "faf-cabinetry-showroom.jpg",
            "cta_href": LANDRUM["booking"],
            "cta_attrs": ' target="_blank" rel="noopener noreferrer" data-book="landrum"',
            "cta_label": "Schedule with Michael",
            "crumbs": [("/", "Home"), ("/areas-we-serve/", "Areas we serve"), ("/landrum-sc/", "Landrum")],
            "showroom": LANDRUM,
            "area_served": "Upstate South Carolina and Western North Carolina",
            "service_name": "Custom cabinetry from the Landrum showroom",
            "sections": [
                {
                    "id": "visit-showroom",
                    "eyebrow": "The showroom",
                    "heading": "A working kitchen inside Foothills Amish Furniture.",
                    "paragraphs": [
                        "The Landrum showroom is the MillerBilt meeting place for Upstate South Carolina and Western North Carolina. It sits inside Foothills Amish Furniture at 106 E. Rutherford St, Landrum, SC 29356. Judson Miller owns MillerBilt Cabinetry in Landrum and Charleston, as well as Foothills Amish Furniture.",
                        "Hours are Monday to Saturday, 10 a.m. to 5 p.m. Sunday is closed. Meetings are by appointment. Call (864) 457-1164, or schedule with Michael Holladay, Director of Cabinetry in Landrum.",
                        "The showroom kitchen is the place to see cabinet doors, finishes, and hardware in person. Sage green cabinets, a wood island, glass-front uppers, and a black curved hood are on view in the current Landrum photographs.",
                    ],
                },
                {
                    "id": "coverage-title",
                    "eyebrow": "Service coverage",
                    "heading": "Upstate South Carolina and Western North Carolina.",
                    "paragraphs": [
                        "From Landrum, MillerBilt works with clients in Greenville, Spartanburg, Asheville, Hendersonville, Tryon, Lake Lure, and The Cliffs communities. Landrum itself sits at the base of the Blue Ridge, just west of I-26 between Spartanburg and Asheville, and a short drive from Tryon across the North Carolina line.",
                        "The work is the same as on the main site: kitchens, baths and vanities, mudrooms, laundry, closets, built-ins, bars, media walls, and workplace millwork. Measurements happen on site. Installation is by MillerBilt's own installers.",
                    ],
                },
                process_section(),
            ],
            "gallery": [
                "landrum-showroom-0241.jpg",
                "landrum-showroom-0236.jpg",
                "landrum-showroom-0237.jpg",
                "landrum-showroom-0234.jpg",
                "landrum-showroom-0229.jpg",
                "Michael-782A7554-bBW_540x.jpg",
            ],
            "gallery_heading": "Inside the Landrum showroom.",
            "gallery_intro": "Photographs of the Landrum showroom kitchen, plus Michael Holladay, Director of Cabinetry in Landrum.",
            "related": LANDRUM_AREAS,
            "faqs": landrum_faqs_base
            + [
                (
                    "Which towns does the Landrum showroom serve?",
                    "The Landrum showroom is the meeting place for Upstate South Carolina and Western North Carolina, including Greenville, Spartanburg, Asheville, Hendersonville, Tryon, Lake Lure, and The Cliffs communities.",
                ),
                (
                    "Does Judson Miller own Foothills Amish Furniture?",
                    "Yes. Judson Miller owns MillerBilt Cabinetry in Landrum and Charleston, as well as Foothills Amish Furniture. The Landrum showroom is inside that furniture store.",
                ),
            ],
        }
    )

    items.append(
        {
            "kind": "showroom",
            "path": "/charleston-sc/",
            "title": "Charleston SC showroom | MillerBilt Cabinetry",
            "description": "Visit MillerBilt Cabinetry in Charleston, SC at 1750 Sam Rittenberg Blvd. Schedule with Lauren Manzin for custom Amish cabinets across Charleston and the Lowcountry.",
            "eyebrow": "Charleston showroom",
            "h1": "MillerBilt Cabinetry Charleston showroom.",
            "lede": "Located independently inside Charleston Amish Furniture at 1750 Sam Rittenberg Blvd. Meetings by appointment with Lauren Manzin.",
            "hero": "faf-cabinetry-charleston.jpg",
            "cta_href": CHARLESTON["booking"],
            "cta_attrs": ' target="_blank" rel="noopener noreferrer" data-book="charleston"',
            "cta_label": "Schedule with Lauren",
            "crumbs": [
                ("/", "Home"),
                ("/areas-we-serve/", "Areas we serve"),
                ("/charleston-sc/", "Charleston"),
            ],
            "showroom": CHARLESTON,
            "area_served": "Charleston and the Lowcountry",
            "service_name": "Custom cabinetry from the Charleston showroom",
            "sections": [
                {
                    "id": "visit-showroom",
                    "eyebrow": "The showroom",
                    "heading": "The MillerBilt cabinetry space in Charleston.",
                    "paragraphs": [
                        "The Charleston showroom is located independently inside Charleston Amish Furniture at 1750 Sam Rittenberg Blvd, Charleston, SC 29407. This is the MillerBilt cabinetry team's space within that store. MillerBilt does not own Charleston Amish Furniture.",
                        "Hours are Monday to Saturday, 10 a.m. to 6 p.m. Sunday is closed. Meetings are by appointment. Call (843) 371-4636, or schedule with Lauren Manzin, Director of Cabinetry in Charleston.",
                        "The showroom kitchen shows white cabinets, brass hardware, a metal range hood with brass straps, and a blue-gray island. It is the place to compare series, finishes, and hardware before drawings begin.",
                    ],
                },
                {
                    "id": "coverage-title",
                    "eyebrow": "Service coverage",
                    "heading": "Charleston and the Lowcountry.",
                    "paragraphs": [
                        "From Charleston, MillerBilt works with clients in Mount Pleasant, Kiawah Island, Daniel Island, Sullivan's Island, Isle of Palms, and Summerville. The Snowy Egret project on Kiawah Island is part of the installed work shown on this site: a green kitchen, blue baths and laundry, a white pantry, cane-front built-ins, and a covered outdoor grill.",
                        "Vintage Homes is the premier Lowcountry builder MillerBilt recommends for custom homes and renovations in the greater Charleston area. Cabinetry still starts with measurements, drawings, and a showroom conversation.",
                    ],
                },
                process_section(),
            ],
            "gallery": [
                "charleston-showroom-0021.jpg",
                "charleston-showroom-0009.jpg",
                "charleston-showroom-0067.jpg",
                "charleston-showroom-0005.jpg",
                "snowy-egret-0133.jpg",
                "lauren-manzin_540x.jpg",
            ],
            "gallery_heading": "Charleston showroom and Kiawah work.",
            "gallery_intro": "Photographs of the Charleston showroom kitchen, the Snowy Egret kitchen on Kiawah, and Lauren Manzin.",
            "related": CHARLESTON_AREAS,
            "faqs": charleston_faqs_base
            + [
                (
                    "Which towns does the Charleston showroom serve?",
                    "The Charleston showroom is the meeting place for Charleston and the Lowcountry, including Mount Pleasant, Kiawah Island, Daniel Island, Sullivan's Island, Isle of Palms, and Summerville.",
                ),
                (
                    "Is the Charleston showroom the same company as Charleston Amish Furniture?",
                    "The MillerBilt cabinetry team meets clients independently inside Charleston Amish Furniture. That is a showroom location, not a statement that MillerBilt owns the furniture store.",
                ),
            ],
        }
    )

    service_pages = [
        {
            "path": "/greenville-sc/",
            "place": "Greenville, SC",
            "title": "Custom cabinets in Greenville SC | MillerBilt Cabinetry",
            "description": "Custom Amish cabinets for Greenville, SC kitchens, homes, and workplaces. Meet MillerBilt at the Landrum showroom and schedule with Michael Holladay.",
            "h1": "Custom cabinets for Greenville homes.",
            "lede": "Greenville clients meet MillerBilt at the Landrum showroom, then the team measures, draws, and installs in Greenville.",
            "hero": "landrum-showroom-0241.jpg",
            "area_served": "Greenville, SC",
            "service_name": "Custom cabinetry in Greenville, SC",
            "showroom": LANDRUM,
            "related": [item for item in LANDRUM_AREAS if item[0] != "/greenville-sc/"]
            + [("/landrum-sc/", "Landrum showroom")],
            "gallery": [
                "landrum-showroom-0241.jpg",
                "white-kitchen-0005.jpg",
                "hobcaw-0214.jpg",
                "landrum-showroom-0236.jpg",
            ],
            "gallery_heading": "Showroom finishes and installed kitchens.",
            "gallery_intro": "Landrum showroom photographs, a white kitchen, and the Hobcaw kitchen. These images are not labeled as Greenville projects.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Greenville",
                    "heading": "Cabinetry for a city of older streets and newer rooms.",
                    "paragraphs": [
                        "Greenville is the largest city in the Upstate, with a compact downtown along the Reedy River and residential streets that run from older in-town houses to later neighborhoods farther out. A kitchen remodel on a close lot has different constraints from a new house with a long island wall. MillerBilt starts with the room as it is: openings, ceiling height, appliance locations, and how the kitchen meets the rooms around it.",
                        "The Landrum showroom is the meeting place for Greenville work. Landrum sits north of Greenville toward the Blue Ridge, inside Foothills Amish Furniture. Clients can see doors, stains, and hardware there before drawings are finished. Bridgeman Builders is the contractor MillerBilt recommends for new home builds and large remodel projects in the South Carolina Upstate and in North Carolina.",
                        "Greenville projects still follow the same three steps used everywhere MillerBilt works. The team measures on site, manages timeline and scope from order through delivery, and installs with MillerBilt's own installers. The goal is a kitchen, bath, mudroom, or built-in that fits the house, not a catalog box forced into the opening.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "What we build",
                    "heading": "Kitchens first, then the rest of the Greenville house.",
                    "paragraphs": [
                        "Most Greenville conversations start with the kitchen: perimeter runs, an island, a pantry wall, and appliance panels if the series allows them. From there the same woods, stains, and hardware can continue into baths, laundry, closets, and a bar or media wall.",
                        "Workplace millwork is available too, for offices, reception, and break rooms. The showroom conversation covers Value, Signature, and Designer so the construction and finish level match the room.",
                    ],
                },
                process_section(),
            ],
            "faqs": landrum_faqs_base
            + [
                (
                    "Do I have to visit Landrum if I live in Greenville?",
                    "The Landrum showroom is the place to see finishes in person. Measurements happen at the Greenville home or workplace. Meetings are by appointment.",
                )
            ],
        },
        {
            "path": "/spartanburg-sc/",
            "place": "Spartanburg, SC",
            "title": "Custom cabinets in Spartanburg SC | MillerBilt Cabinetry",
            "description": "Custom Amish cabinets for Spartanburg, SC. The MillerBilt Landrum showroom is in Spartanburg County. Schedule with Michael Holladay.",
            "h1": "Custom cabinets for Spartanburg, from Landrum.",
            "lede": "Landrum is in Spartanburg County. Spartanburg clients can see the showroom kitchen, then have the team measure at the house.",
            "hero": "faf-cabinetry-showroom.jpg",
            "area_served": "Spartanburg, SC",
            "service_name": "Custom cabinetry in Spartanburg, SC",
            "showroom": LANDRUM,
            "related": [item for item in LANDRUM_AREAS if item[0] != "/spartanburg-sc/"]
            + [("/landrum-sc/", "Landrum showroom")],
            "gallery": [
                "faf-cabinetry-showroom.jpg",
                "landrum-showroom-0237.jpg",
                "landrum-showroom-0234.jpg",
                "faf-cabinetry-g08.jpg",
            ],
            "gallery_heading": "The Landrum showroom kitchen.",
            "gallery_intro": "Spartanburg County clients can see these Landrum showroom rooms in person by appointment.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Spartanburg",
                    "heading": "A county-seat city with the showroom already in the county.",
                    "paragraphs": [
                        "Spartanburg is the county seat, with a downtown core, former mill villages, and residential streets that spread toward Landrum and the North Carolina line. Because the Landrum showroom is in Spartanburg County, many local clients can see cabinet samples without driving to Greenville or Charleston.",
                        "Houses in and around Spartanburg range from compact kitchens in older mill housing to larger rooms in later subdivisions. MillerBilt measures the actual room, draws the cabinets to that room, and keeps one point of contact through delivery and installation.",
                        "The showroom address is 106 E. Rutherford St, Landrum, SC 29356, inside Foothills Amish Furniture. Michael Holladay leads cabinetry there. Hours are Monday to Saturday, 10 a.m. to 5 p.m., with meetings by appointment.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "Local work",
                    "heading": "Kitchens, storage, and rooms that have to work every day.",
                    "paragraphs": [
                        "Spartanburg clients often need a kitchen that can take daily cooking, plus laundry or mudroom storage that the original house never planned. MillerBilt builds those rooms as custom cabinets, not as a furniture package.",
                        "If a project is a new home or a large remodel in the Upstate, Bridgeman Builders is the contractor MillerBilt recommends. The cabinetry team still owns the measure, drawings, and install.",
                    ],
                },
                process_section(),
            ],
            "faqs": landrum_faqs_base
            + [
                (
                    "Is the Landrum showroom in Spartanburg County?",
                    "Yes. Landrum is in Spartanburg County, and the MillerBilt showroom is at 106 E. Rutherford St, Landrum, SC 29356.",
                )
            ],
        },
        {
            "path": "/asheville-nc/",
            "place": "Asheville, NC",
            "title": "Custom cabinets in Asheville NC | MillerBilt Cabinetry",
            "description": "Custom Amish cabinets for Asheville, NC. MillerBilt serves Western North Carolina from the Landrum, SC showroom. Schedule with Michael Holladay.",
            "h1": "Custom cabinets for Asheville and nearby mountain homes.",
            "lede": "Asheville is the northern end of the area MillerBilt already describes: from Kiawah to Asheville. Meetings start at the Landrum showroom.",
            "hero": "landrum-showroom-0234.jpg",
            "area_served": "Asheville, NC",
            "service_name": "Custom cabinetry in Asheville, NC",
            "showroom": LANDRUM,
            "related": [item for item in LANDRUM_AREAS if item[0] != "/asheville-nc/"]
            + [("/landrum-sc/", "Landrum showroom")],
            "gallery": [
                "landrum-showroom-0234.jpg",
                "landrum-showroom-0229.jpg",
                "white-kitchen-0005.jpg",
                "hobcaw-0214.jpg",
            ],
            "gallery_heading": "Finishes to review before mountain installation.",
            "gallery_intro": "Landrum showroom storage and installed kitchens. Finish samples are worth seeing in your own light.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Asheville",
                    "heading": "Mountain houses, older neighborhoods, and rooms that need a closer measure.",
                    "paragraphs": [
                        "Asheville sits in the Blue Ridge, with historic neighborhoods close to downtown and later houses on ridges and wooded lots around the city. Kitchens in those houses often have uneven walls, strong daylight from one side, or a view that the cabinet layout should not ignore. MillerBilt measures on site so the drawings follow the room.",
                        "The public site already places the work from Kiawah to Asheville. For Asheville and the rest of Western North Carolina, the meeting showroom is Landrum, South Carolina, south of the city toward the state line. Michael Holladay is Director of Cabinetry there.",
                        "Wood choice and finish deserve a closer look in the light of the actual house. Oak, maple, cherry, hickory, and walnut each bring their own grain. The Landrum showroom is where those samples can be compared before the order is placed.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "Rooms",
                    "heading": "Kitchens, baths, and built-ins for Asheville houses.",
                    "paragraphs": [
                        "An Asheville kitchen may need a pantry wall, a window sink, or appliance panels that sit quietly in an older room. Bath vanities, laundry, and built-ins can follow the same finish plan so the house feels consistent.",
                        "MillerBilt's installers deliver and install on site. The project manager stays the point of contact from order through delivery.",
                    ],
                },
                process_section(),
            ],
            "faqs": landrum_faqs_base
            + [
                (
                    "Does MillerBilt serve Asheville from Landrum?",
                    "Yes. Asheville clients meet the team at the Landrum showroom. Measurements and installation happen at the Asheville home or workplace.",
                )
            ],
        },
        {
            "path": "/hendersonville-nc/",
            "place": "Hendersonville, NC",
            "title": "Custom cabinets in Hendersonville NC | MillerBilt Cabinetry",
            "description": "Custom Amish cabinets for Hendersonville, NC. Meet MillerBilt at the Landrum showroom, between the Upstate and Asheville. Schedule with Michael Holladay.",
            "h1": "Custom cabinets for Hendersonville.",
            "lede": "Hendersonville sits between Asheville and the South Carolina line. Landrum is the MillerBilt showroom for that stretch of Western North Carolina.",
            "hero": "landrum-showroom-0232.jpg",
            "area_served": "Hendersonville, NC",
            "service_name": "Custom cabinetry in Hendersonville, NC",
            "showroom": LANDRUM,
            "related": [item for item in LANDRUM_AREAS if item[0] != "/hendersonville-nc/"]
            + [("/landrum-sc/", "Landrum showroom")],
            "gallery": [
                "landrum-showroom-0232.jpg",
                "landrum-showroom-0241.jpg",
                "faf-cabinetry-g08.jpg",
                "white-kitchen-0005.jpg",
            ],
            "gallery_heading": "Showroom seating, storage, and kitchen examples.",
            "gallery_intro": "Landrum showroom photographs and installed kitchens clients can discuss during a Hendersonville project.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Hendersonville",
                    "heading": "A Main Street town with houses that still need a full measure.",
                    "paragraphs": [
                        "Hendersonville is the Henderson County seat, known for its Main Street and for residential areas that spread toward Flat Rock and the surrounding county. Some kitchens sit in older in-town houses. Others belong to later homes on larger lots. Both need cabinets drawn to the room, not chosen only by a door style.",
                        "Landrum is south of Hendersonville, across the state line, and is the MillerBilt showroom for this part of Western North Carolina. Clients can review series, stains, and hardware there with Michael Holladay, then have the team measure in Hendersonville.",
                        "The same cabinetry team that works in the Upstate handles Hendersonville projects. That includes kitchens, baths, laundry, closets, and built-ins, with installation by MillerBilt's own installers.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "Planning",
                    "heading": "See the finish in Landrum, then fit it to the Hendersonville room.",
                    "paragraphs": [
                        "A finish that looks right under showroom light can shift in a Hendersonville kitchen with different windows. The published note on Amish cabinetry already asks clients to see samples in their own light. That advice applies here.",
                        "Value, Signature, and Designer remain the three series. The team helps clients choose in the showroom. Hardware allowances, when offered, are optional and are not cabinet prices.",
                    ],
                },
                process_section(),
            ],
            "faqs": landrum_faqs_base
            + [
                (
                    "Where do Hendersonville clients meet MillerBilt?",
                    "Hendersonville clients meet at the Landrum showroom, 106 E. Rutherford St, Landrum, SC 29356. Meetings are by appointment.",
                )
            ],
        },
        {
            "path": "/tryon-nc/",
            "place": "Tryon, NC",
            "title": "Custom cabinets in Tryon NC | MillerBilt Cabinetry",
            "description": "Custom Amish cabinets for Tryon, NC. Tryon sits just across the state line from the MillerBilt Landrum showroom. Schedule with Michael Holladay.",
            "h1": "Custom cabinets for Tryon, next door to Landrum.",
            "lede": "Tryon, North Carolina, and Landrum, South Carolina, sit on either side of the state line. The Landrum showroom is the closest MillerBilt meeting place.",
            "hero": "landrum-showroom-0236.jpg",
            "area_served": "Tryon, NC",
            "service_name": "Custom cabinetry in Tryon, NC",
            "showroom": LANDRUM,
            "related": [item for item in LANDRUM_AREAS if item[0] != "/tryon-nc/"]
            + [("/landrum-sc/", "Landrum showroom")],
            "gallery": [
                "landrum-showroom-0236.jpg",
                "faf-cabinetry-showroom.jpg",
                "landrum-showroom-0238.jpg",
                "hobcaw-0214.jpg",
            ],
            "gallery_heading": "The Landrum showroom, a short drive from Tryon.",
            "gallery_intro": "Tryon clients can review these Landrum showroom rooms by appointment.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Tryon",
                    "heading": "A foothills town whose daily life already crosses into Landrum.",
                    "paragraphs": [
                        "Tryon is a small Polk County town in the Blue Ridge foothills, known locally for its downtown and for the equestrian country around it. Landrum is the neighboring South Carolina town, a few miles away. Many people already move between the two for errands. The MillerBilt showroom is on that Landrum side, at 106 E. Rutherford St.",
                        "Tryon houses include in-town rooms and country houses outside the center. A kitchen in either setting still needs on-site measurements. Ceiling height, window placement, and the path from the kitchen to a mudroom or pantry change the drawing.",
                        "Because the showroom is so close, Tryon clients can compare doors and finishes in Landrum without treating the appointment as a long trip. Michael Holladay is Director of Cabinetry in Landrum. Call (864) 457-1164 or use his booking page.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "Fit",
                    "heading": "Cabinets for Tryon kitchens, tack rooms of daily life, and the rest of the house.",
                    "paragraphs": [
                        "Tryon projects can include a kitchen, a hardworking mudroom, laundry, and storage that has to stand up to country living. MillerBilt builds those as custom cabinets in the chosen series.",
                        "The state line does not change the process. Measure and design, manage the project, then install with MillerBilt's own team.",
                    ],
                },
                process_section(),
            ],
            "faqs": landrum_faqs_base
            + [
                (
                    "How close is the Landrum showroom to Tryon?",
                    "Tryon and Landrum are neighboring towns on either side of the North Carolina and South Carolina line. The showroom is at 106 E. Rutherford St in Landrum.",
                )
            ],
        },
        {
            "path": "/lake-lure-nc/",
            "place": "Lake Lure and The Cliffs",
            "title": "Custom cabinets for Lake Lure and The Cliffs | MillerBilt",
            "description": "Custom Amish cabinets for Lake Lure, NC and The Cliffs communities in the Carolinas. Meet MillerBilt at the Landrum showroom and schedule with Michael Holladay.",
            "h1": "Custom cabinets for Lake Lure and The Cliffs.",
            "lede": "Lake Lure is a mountain lake town in Rutherford County. The Cliffs are separate private communities in the Carolinas, including The Cliffs at Glassy in Landrum.",
            "hero": "landrum-showroom-0229.jpg",
            "area_served": "Lake Lure, NC and The Cliffs communities",
            "service_name": "Custom cabinetry for Lake Lure and The Cliffs",
            "showroom": LANDRUM,
            "related": [item for item in LANDRUM_AREAS if item[0] != "/lake-lure-nc/"]
            + [("/landrum-sc/", "Landrum showroom")],
            "gallery": [
                "landrum-showroom-0229.jpg",
                "landrum-showroom-0234.jpg",
                "snowy-egret-0144.jpg",
                "white-kitchen-0005.jpg",
            ],
            "gallery_heading": "Storage, tall cabinets, and finished rooms.",
            "gallery_intro": "Landrum showroom storage, plus installed built-ins and a white kitchen. These photographs are not labeled as Lake Lure or Cliffs projects.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Lake Lure and The Cliffs",
                    "heading": "Two different landscapes that still meet in Landrum.",
                    "paragraphs": [
                        "Lake Lure is a town around a mountain lake in Rutherford County, North Carolina, east of Asheville and north of the Landrum and Tryon foothills. Houses there often look toward water, trees, or a slope. Cabinets have to fit those rooms, including kitchens that open to a view and storage that a weekend or full-time house actually uses.",
                        "The Cliffs are a separate group of private communities. The published communities are Glassy in Landrum, SC; Valley and Mountain Park in Travelers Rest, SC; Keowee Falls, Keowee Springs, and Keowee Vineyards on Lake Keowee; and Walnut Cove in Arden, NC, south of Asheville. The Cliffs at Glassy is in Landrum, the same town as the MillerBilt showroom. Lake Lure is not a Cliffs community.",
                        "MillerBilt does not publish a project list for Lake Lure or for any Cliffs community. What the team can say is that Landrum is the showroom for this mountain and foothills region, and that measurements, drawings, and installation follow the same process used elsewhere.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "Planning",
                    "heading": "Showroom samples first, then a measure at the house.",
                    "paragraphs": [
                        "Whether the house is on Lake Lure or in a Cliffs community, the useful first step is a Landrum appointment. Clients can see the showroom kitchen, compare series, and talk through how the rooms are used.",
                        "After that, the team measures on site. Mountain and lake houses often have glass, stone, or long views that affect where tall cabinets and islands should sit. The drawings follow those conditions.",
                    ],
                },
                process_section(),
            ],
            "faqs": landrum_faqs_base
            + [
                (
                    "Is Lake Lure part of The Cliffs?",
                    "No. Lake Lure is a town in Rutherford County, North Carolina. The Cliffs are separate private communities, including The Cliffs at Glassy in Landrum, SC.",
                ),
                (
                    "Which showroom serves Lake Lure and The Cliffs?",
                    "The Landrum showroom serves this region. Schedule with Michael Holladay, or call (864) 457-1164.",
                ),
            ],
        },
        {
            "path": "/mount-pleasant-sc/",
            "place": "Mount Pleasant, SC",
            "title": "Custom cabinets in Mount Pleasant SC | MillerBilt Cabinetry",
            "description": "Custom Amish cabinets for Mount Pleasant, SC. Meet MillerBilt at the Charleston showroom and schedule with Lauren Manzin.",
            "h1": "Custom cabinets for Mount Pleasant.",
            "lede": "Mount Pleasant sits across the Cooper River from downtown Charleston. Clients meet MillerBilt at the Charleston showroom on Sam Rittenberg Boulevard.",
            "hero": "charleston-showroom-0021.jpg",
            "area_served": "Mount Pleasant, SC",
            "service_name": "Custom cabinetry in Mount Pleasant, SC",
            "showroom": CHARLESTON,
            "related": [item for item in CHARLESTON_AREAS if item[0] != "/mount-pleasant-sc/"]
            + [("/charleston-sc/", "Charleston showroom")],
            "gallery": [
                "charleston-showroom-0021.jpg",
                "charleston-showroom-0067.jpg",
                "snowy-egret-0133.jpg",
                "hobcaw-0214.jpg",
            ],
            "gallery_heading": "Charleston showroom rooms and Lowcountry kitchens.",
            "gallery_intro": "Charleston showroom photographs, the Snowy Egret kitchen on Kiawah, and the Hobcaw kitchen.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Mount Pleasant",
                    "heading": "Old Village streets, later neighborhoods, and kitchens that have to live with Lowcountry light.",
                    "paragraphs": [
                        "Mount Pleasant is a large town across the Cooper River from the Charleston peninsula. The Old Village has older houses on a tighter street grid. Later neighborhoods farther north and east have different kitchen sizes, garage entries, and family rooms. MillerBilt measures the house in front of the team rather than assuming one Mount Pleasant floor plan.",
                        "The Charleston showroom is located independently inside Charleston Amish Furniture at 1750 Sam Rittenberg Blvd. Lauren Manzin is Director of Cabinetry in Charleston. Meetings are by appointment. Hours are Monday to Saturday, 10 a.m. to 6 p.m.",
                        "Vintage Homes is the Lowcountry builder MillerBilt recommends for custom homes and renovations in the greater Charleston area. Whether the project is a renovation or a new house, cabinetry still starts with drawings that fit the room.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "Rooms",
                    "heading": "Kitchens, baths, and storage for Mount Pleasant houses.",
                    "paragraphs": [
                        "A Mount Pleasant kitchen may need a hardworking island, a pantry, and a mudroom that catches beach and school traffic. Bath vanities, laundry, and closets can follow the same finish so the house stays consistent.",
                        "The Charleston showroom is where series and hardware are compared. Installation is by MillerBilt's own installers.",
                    ],
                },
                process_section(),
            ],
            "faqs": charleston_faqs_base
            + [
                (
                    "Where do Mount Pleasant clients meet MillerBilt?",
                    "Mount Pleasant clients meet at the Charleston showroom, 1750 Sam Rittenberg Blvd, Charleston, SC 29407. Meetings are by appointment with Lauren Manzin.",
                )
            ],
        },
        {
            "path": "/kiawah-island-sc/",
            "place": "Kiawah Island, SC",
            "title": "Custom cabinets on Kiawah Island SC | MillerBilt Cabinetry",
            "description": "Custom Amish cabinets for Kiawah Island, SC, including the Snowy Egret project. Meet MillerBilt at the Charleston showroom and schedule with Lauren Manzin.",
            "h1": "Custom cabinets for Kiawah Island.",
            "lede": "Snowy Egret is a Kiawah project already shown on this site: a green kitchen, blue baths and laundry, built-ins, and a covered outdoor grill.",
            "hero": "snowy-egret-0133.jpg",
            "area_served": "Kiawah Island, SC",
            "service_name": "Custom cabinetry on Kiawah Island, SC",
            "showroom": CHARLESTON,
            "related": [item for item in CHARLESTON_AREAS if item[0] != "/kiawah-island-sc/"]
            + [("/charleston-sc/", "Charleston showroom")],
            "gallery": [
                "snowy-egret-0133.jpg",
                "snowy-egret-0105.jpg",
                "snowy-egret-0092.jpg",
                "snowy-egret-0137.jpg",
                "snowy-egret-0134.jpg",
                "snowy-egret-0144.jpg",
                "snowy-egret-0135.jpg",
                "snowy-egret-0084.jpg",
            ],
            "gallery_heading": "Snowy Egret, Kiawah.",
            "gallery_intro": "Installed photographs from the Snowy Egret project on Kiawah Island: kitchen, bath, laundry, built-ins, outdoor grill, and media wall.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Kiawah Island",
                    "heading": "A barrier island project already on the record.",
                    "paragraphs": [
                        "Kiawah Island is a barrier island southwest of Charleston, with houses that sit close to marsh, maritime forest, and the Atlantic. The public MillerBilt site already names Kiawah as one end of the service area, from Kiawah to Asheville, and shows the Snowy Egret project there.",
                        "Snowy Egret includes a green kitchen with a marble island and a black curved hood, blue baths and laundry, a white pantry and glass-front storage, cane-front built-ins, a covered outdoor grill, and a media wall. Those photographs are the installed work this page can show. They are not a promise that every Kiawah house will look the same.",
                        "Kiawah clients meet the team at the Charleston showroom, located independently inside Charleston Amish Furniture. Lauren Manzin is Director of Cabinetry in Charleston. From there the work moves to on-site measurement, drawings, and installation.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "Whole-house work",
                    "heading": "Kiawah rooms beyond the kitchen.",
                    "paragraphs": [
                        "Snowy Egret is useful because it shows more than one room: kitchen, baths, laundry, pantry storage, dining built-ins, an outdoor grill, and a media wall. That is the same range MillerBilt describes on the main site.",
                        "Island houses still need a practical conversation about finish samples in the light of the room. The Charleston showroom is the place to start that conversation.",
                    ],
                },
                process_section(),
            ],
            "faqs": charleston_faqs_base
            + [
                (
                    "Has MillerBilt published a Kiawah project?",
                    "Yes. The Snowy Egret project on Kiawah is shown on the MillerBilt site, including the green kitchen, blue baths and laundry, built-ins, and a covered outdoor grill.",
                )
            ],
        },
        {
            "path": "/daniel-island-sc/",
            "place": "Daniel Island, SC",
            "title": "Custom cabinets on Daniel Island SC | MillerBilt Cabinetry",
            "description": "Custom Amish cabinets for Daniel Island, SC. Meet MillerBilt at the Charleston showroom and schedule with Lauren Manzin.",
            "h1": "Custom cabinets for Daniel Island.",
            "lede": "Daniel Island is a planned community in the Cooper River, within the City of Charleston. Cabinetry meetings start at the Charleston showroom.",
            "hero": "charleston-showroom-0009.jpg",
            "area_served": "Daniel Island, SC",
            "service_name": "Custom cabinetry on Daniel Island, SC",
            "showroom": CHARLESTON,
            "related": [item for item in CHARLESTON_AREAS if item[0] != "/daniel-island-sc/"]
            + [("/charleston-sc/", "Charleston showroom")],
            "gallery": [
                "charleston-showroom-0009.jpg",
                "charleston-showroom-0005.jpg",
                "snowy-egret-0092.jpg",
                "white-kitchen-0005.jpg",
            ],
            "gallery_heading": "Showroom kitchens and installed rooms.",
            "gallery_intro": "Charleston showroom photographs, a Snowy Egret kitchen view, and a white kitchen. These images are not labeled as Daniel Island projects.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Daniel Island",
                    "heading": "A planned town with houses that still need custom drawings.",
                    "paragraphs": [
                        "Daniel Island sits in the Cooper River, connected to Mount Pleasant and downtown Charleston by bridges. It is a planned community with parks, a town center, and houses built over a relatively short span of years. Even in a planned neighborhood, kitchens differ: island length, pantry walls, and how the kitchen opens to a porch or family room.",
                        "MillerBilt meets Daniel Island clients at the Charleston showroom on Sam Rittenberg Boulevard. Lauren Manzin leads cabinetry there. The showroom kitchen, with white cabinets, brass hardware, and a blue-gray island, is the place to compare construction and finish before the order.",
                        "A Daniel Island project can be a first kitchen after move-in, a later remodel, or cabinetry for a new house. The process stays the same: measure, draw, manage, and install.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "Daily use",
                    "heading": "Kitchens and storage that match how the house is used.",
                    "paragraphs": [
                        "Daniel Island houses often need a kitchen that can handle weekday cooking and weekend guests, plus laundry, closets, and a mudroom or drop zone. MillerBilt can carry one finish plan through those rooms.",
                        "Vintage Homes is the builder MillerBilt recommends for custom homes and renovations in the greater Charleston area. Cabinetry appointments remain with the MillerBilt team.",
                    ],
                },
                process_section(),
            ],
            "faqs": charleston_faqs_base
            + [
                (
                    "Do Daniel Island clients visit the Charleston showroom?",
                    "Yes. Daniel Island is served from the Charleston showroom at 1750 Sam Rittenberg Blvd. Meetings are by appointment.",
                )
            ],
        },
        {
            "path": "/sullivans-island-sc/",
            "place": "Sullivan's Island and Isle of Palms",
            "title": "Custom cabinets on Sullivan's Island and Isle of Palms | MillerBilt",
            "description": "Custom Amish cabinets for Sullivan's Island and Isle of Palms, SC. Meet MillerBilt at the Charleston showroom and schedule with Lauren Manzin.",
            "h1": "Custom cabinets for Sullivan's Island and Isle of Palms.",
            "lede": "These barrier islands sit east of Mount Pleasant. Clients meet MillerBilt at the Charleston showroom, then the team measures at the house.",
            "hero": "charleston-showroom-0064.jpg",
            "area_served": "Sullivan's Island and Isle of Palms, SC",
            "service_name": "Custom cabinetry on Sullivan's Island and Isle of Palms",
            "showroom": CHARLESTON,
            "related": [item for item in CHARLESTON_AREAS if item[0] != "/sullivans-island-sc/"]
            + [("/charleston-sc/", "Charleston showroom")],
            "gallery": [
                "charleston-showroom-0064.jpg",
                "charleston-showroom-0067.jpg",
                "snowy-egret-0135.jpg",
                "snowy-egret-0105.jpg",
            ],
            "gallery_heading": "Charleston showroom details and Lowcountry installed work.",
            "gallery_intro": "Charleston showroom photographs and Snowy Egret rooms from Kiawah. These images are not labeled as Sullivan's Island or Isle of Palms projects.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Barrier islands",
                    "heading": "Two islands, one Charleston showroom.",
                    "paragraphs": [
                        "Sullivan's Island and Isle of Palms are neighboring barrier islands east of Mount Pleasant. Sullivan's Island is smaller and more residential, with houses close to the beach and the marsh. Isle of Palms has a longer commercial strip and a wider mix of full-time and second homes. Both islands put kitchens in houses that deal with salt air, bright coastal light, and rooms that open toward porches.",
                        "MillerBilt does not publish a project list for either island. The Lowcountry meeting place is the Charleston showroom, located independently inside Charleston Amish Furniture at 1750 Sam Rittenberg Blvd. Lauren Manzin is Director of Cabinetry there.",
                        "Coastal houses still need ordinary careful cabinet work: a true measure, drawings that respect windows and porch doors, and installation that fits the finished openings. Finish samples should be seen in the light of the island house, not only in the showroom.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "Rooms",
                    "heading": "Kitchens, outdoor connections, and storage for island houses.",
                    "paragraphs": [
                        "An island kitchen often has to work for daily meals and for a house that fills on weekends. Pantry storage, a hardworking sink wall, and a nearby mudroom or laundry can matter as much as the island itself.",
                        "The Snowy Egret project on Kiawah shows how MillerBilt has handled a Lowcountry kitchen, baths, laundry, built-ins, and a covered outdoor grill. That project is on Kiawah, not on Sullivan's Island or Isle of Palms, and it is shown here as installed work from the same coastal region.",
                    ],
                },
                process_section(),
            ],
            "faqs": charleston_faqs_base
            + [
                (
                    "Does one page cover both Sullivan's Island and Isle of Palms?",
                    "Yes. Both barrier islands are served from the Charleston showroom. Meetings are by appointment with Lauren Manzin.",
                )
            ],
        },
        {
            "path": "/summerville-sc/",
            "place": "Summerville, SC",
            "title": "Custom cabinets in Summerville SC | MillerBilt Cabinetry",
            "description": "Custom Amish cabinets for Summerville, SC. Meet MillerBilt at the Charleston showroom and schedule with Lauren Manzin.",
            "h1": "Custom cabinets for Summerville.",
            "lede": "Summerville sits northwest of Charleston, with a historic district and newer neighborhoods around it. The Charleston showroom is the MillerBilt meeting place.",
            "hero": "faf-cabinetry-charleston.jpg",
            "area_served": "Summerville, SC",
            "service_name": "Custom cabinetry in Summerville, SC",
            "showroom": CHARLESTON,
            "related": [item for item in CHARLESTON_AREAS if item[0] != "/summerville-sc/"]
            + [("/charleston-sc/", "Charleston showroom")],
            "gallery": [
                "faf-cabinetry-charleston.jpg",
                "charleston-showroom-0021.jpg",
                "hobcaw-0214.jpg",
                "white-kitchen-0005.jpg",
            ],
            "gallery_heading": "Charleston showroom and installed kitchens.",
            "gallery_intro": "Charleston showroom photographs, the Hobcaw kitchen, and a white kitchen. These images are not labeled as Summerville projects.",
            "sections": [
                {
                    "id": "local-title",
                    "eyebrow": "Summerville",
                    "heading": "Flowertown houses, older streets, and later neighborhoods.",
                    "paragraphs": [
                        "Summerville is known as Flowertown in the Pines. The historic district has older houses under a heavy tree canopy. Around that core, later neighborhoods and new construction stretch through Dorchester and nearby counties. A kitchen in an older Summerville house may have tight walls and original openings. A newer house may have a larger island and a pantry the original plan already reserved.",
                        "MillerBilt meets Summerville clients at the Charleston showroom, 1750 Sam Rittenberg Blvd, located independently inside Charleston Amish Furniture. Lauren Manzin is Director of Cabinetry in Charleston. Hours are Monday to Saturday, 10 a.m. to 6 p.m. Sunday is closed. Meetings are by appointment.",
                        "The work can cover a kitchen remodel, a bath, laundry, closets, or built-ins. Measurements happen in Summerville. Finish choices can be reviewed in Charleston before the drawings are finalized.",
                    ],
                },
                {
                    "id": "rooms-title",
                    "eyebrow": "Planning",
                    "heading": "A showroom visit, then a Summerville measure.",
                    "paragraphs": [
                        "Summerville clients can use the Charleston appointment to compare Value, Signature, and Designer, then schedule the on-site measure. One point of contact stays with the project through delivery.",
                        "Vintage Homes is the builder MillerBilt recommends for custom homes and renovations in the greater Charleston area, which includes Summerville work that involves a builder. The cabinetry team still handles the cabinets.",
                    ],
                },
                process_section(),
            ],
            "faqs": charleston_faqs_base
            + [
                (
                    "Where do Summerville clients meet MillerBilt?",
                    "Summerville clients meet at the Charleston showroom, 1750 Sam Rittenberg Blvd, Charleston, SC 29407. Meetings are by appointment with Lauren Manzin.",
                )
            ],
        },
    ]

    for raw in service_pages:
        showroom = raw["showroom"]
        booking_attrs = (
            f' target="_blank" rel="noopener noreferrer" data-book="{showroom["key"]}"'
        )
        items.append(
            {
                "kind": "area",
                "path": raw["path"],
                "title": raw["title"],
                "description": raw["description"],
                "eyebrow": raw["place"],
                "h1": raw["h1"],
                "lede": raw["lede"],
                "hero": raw["hero"],
                "cta_href": showroom["booking"],
                "cta_attrs": booking_attrs,
                "cta_label": f"Schedule with {showroom['director'].split()[0]}",
                "crumbs": [
                    ("/", "Home"),
                    ("/areas-we-serve/", "Areas we serve"),
                    (showroom["page"], showroom["short"]),
                    (raw["path"], raw["place"]),
                ],
                "showroom": showroom,
                "area_served": raw["area_served"],
                "service_name": raw["service_name"],
                "sections": raw["sections"],
                "gallery": raw["gallery"],
                "gallery_heading": raw["gallery_heading"],
                "gallery_intro": raw["gallery_intro"],
                "related": raw["related"],
                "faqs": raw["faqs"],
            }
        )
    return items


def write_pages(all_pages: list[dict]) -> None:
    for page in all_pages:
        directory = ROOT / page["path"].strip("/")
        directory.mkdir(parents=True, exist_ok=True)
        html_out = render_page(page)
        for dash in ("\u2014", "\u2013"):
            if dash in html_out:
                raise SystemExit(f"Forbidden dash in {page['path']}")
        (directory / "index.html").write_text(html_out, encoding="utf-8")


def update_sitemap(all_pages: list[dict]) -> None:
    path = ROOT / "sitemap.xml"
    text = path.read_text(encoding="utf-8")
    for page in all_pages:
        loc = f"{SITE}{page['path']}"
        text = re.sub(
            rf"  <url>\s*<loc>{re.escape(loc)}</loc>.*?</url>\n",
            "",
            text,
            flags=re.S,
        )
    blocks = []
    for page in all_pages:
        images = [page["hero"], *page.get("gallery", [])]
        seen = []
        image_xml = []
        for filename in images:
            if filename in seen or filename not in IMAGES:
                continue
            seen.append(filename)
            meta = IMAGES[filename]
            image_xml.append(
                "    <image:image>\n"
                f"      <image:loc>{SITE}/images/{filename}</image:loc>\n"
                f"      <image:title>{html.escape(meta['caption'])}</image:title>\n"
                f"      <image:caption>{html.escape(meta['alt'])}</image:caption>\n"
                "    </image:image>"
            )
        blocks.append(
            "  <url>\n"
            f"    <loc>{SITE}{page['path']}</loc>\n"
            + "\n".join(image_xml)
            + "\n  </url>"
        )
    insert = "\n".join(blocks) + "\n"
    marker = "  <url>\n    <loc>https://millerbilt.com/llms.txt</loc>"
    if marker not in text:
        raise SystemExit("Could not find llms.txt sitemap marker")
    text = text.replace(marker, insert + marker, 1)
    path.write_text(text, encoding="utf-8")


def upsert_section(path: Path, heading: str, body: str, before: str | None = None) -> None:
    text = path.read_text(encoding="utf-8")
    section = f"{heading}\n\n{body.strip()}\n"
    pattern = rf"{re.escape(heading)}\n.*?(?=\n## |\Z)"
    if re.search(pattern, text, flags=re.S):
        text = re.sub(pattern, section.rstrip() + "\n", text, count=1, flags=re.S)
    elif before and before in text:
        text = text.replace(before, section + "\n" + before, 1)
    else:
        text = text.rstrip() + "\n\n" + section
    path.write_text(text, encoding="utf-8")


def update_llms(all_pages: list[dict]) -> None:
    lines = [
        "MillerBilt publishes a locations hub, two showroom pages, and town pages.",
        "",
        f"- Areas we serve: {SITE}/areas-we-serve/",
        f"- Landrum showroom: {SITE}/landrum-sc/",
        f"- Charleston showroom: {SITE}/charleston-sc/",
    ]
    for page in all_pages:
        if page["kind"] == "area":
            lines.append(f"- {page['area_served']}: {SITE}{page['path']}")
    body = "\n".join(lines)
    upsert_section(ROOT / "llms.txt", "## Location pages", body, before="## More detail")
    full_body = (
        body
        + "\n\nLandrum pages use Michael Holladay's booking link. Charleston pages use Lauren Manzin's booking link. "
        "The Charleston showroom is located independently inside Charleston Amish Furniture. "
        "Do not say Judson owns that furniture store."
    )
    upsert_section(
        ROOT / "llms-full.txt",
        "## Location pages",
        full_body,
        before="## What not to claim",
    )


def main() -> None:
    all_pages = pages()
    write_pages(all_pages)
    update_sitemap(all_pages)
    update_llms(all_pages)
    print(f"Wrote {len(all_pages)} location pages")


if __name__ == "__main__":
    main()
