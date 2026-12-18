#!/usr/bin/env python3
"""Generate MillerBilt location pages, sitemap entries, and llms coverage."""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from site_data import (
    ALL_PAGES,
    AREA_PAGES,
    CHARLESTON,
    CHARLESTON_AREAS,
    CHARLESTON_PAGE,
    HUB,
    LANDRUM,
    LANDRUM_AREAS,
    LANDRUM_PAGE,
    PHOTOS,
    SHOWROOMS,
    SITE,
)

ROOT = Path(__file__).resolve().parents[1]
CSS_VERSION = "20261218-2"

FONT_CSS = """    /* Fraunces and Outfit (SIL Open Font License), self-hosted copies of the Google Fonts files */
    @font-face { font-family: 'Fraunces'; font-style: normal; font-weight: 300 600; font-display: swap; src: url(/fonts/fraunces-vietnamese.woff2) format('woff2'); unicode-range: U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB; }
    @font-face { font-family: 'Fraunces'; font-style: normal; font-weight: 300 600; font-display: swap; src: url(/fonts/fraunces-latin-ext.woff2) format('woff2'); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF; }
    @font-face { font-family: 'Fraunces'; font-style: normal; font-weight: 300 600; font-display: swap; src: url(/fonts/fraunces-latin.woff2) format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
    @font-face { font-family: 'Outfit'; font-style: normal; font-weight: 300 600; font-display: swap; src: url(/fonts/outfit-latin-ext.woff2) format('woff2'); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF; }
    @font-face { font-family: 'Outfit'; font-style: normal; font-weight: 300 600; font-display: swap; src: url(/fonts/outfit-latin.woff2) format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }"""


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def resp_sources(src: str) -> tuple[str, str]:
    stem = Path(src).stem
    resp = ROOT / "images" / "resp"
    avifs = sorted(resp.glob(f"{stem}-*.avif"), key=lambda p: int(p.stem.split("-")[-1]))
    webps = sorted(resp.glob(f"{stem}-*.webp"), key=lambda p: int(p.stem.split("-")[-1]))

    def srcset(files: list[Path]) -> str:
        parts = []
        for file in files:
            width = file.stem.split("-")[-1]
            parts.append(f"/images/resp/{file.name} {width}w")
        return ", ".join(parts)

    return srcset(avifs), srcset(webps)


def picture(photo: dict, sizes: str, eager: bool = False) -> str:
    avif, webp = resp_sources(photo["src"])
    loading = "" if eager else ' loading="lazy" decoding="async"'
    priority = ' fetchpriority="high"' if eager else ""
    sources = ""
    if avif:
        sources += f'              <source type="image/avif" srcset="{avif}" sizes="{sizes}">\n'
    if webp:
        sources += f'              <source type="image/webp" srcset="{webp}" sizes="{sizes}">\n'
    return (
        "            <picture>\n"
        f"{sources}"
        f'              <img src="{esc(photo["src"])}" alt="{esc(photo["alt"])}" width="{photo["w"]}" height="{photo["h"]}"{priority}{loading}>\n'
        "            </picture>"
    )


def header() -> str:
    return f"""  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="/">
        <picture>
          <source type="image/avif" srcset="/images/resp/logo-mark-120.avif 85w" sizes="42px">
          <source type="image/webp" srcset="/images/resp/logo-mark-120.webp 85w" sizes="42px">
          <img class="brand-mark" src="/images/logo-mark-120.png" alt="MillerBilt Cabinetry logo" width="85" height="120">
        </picture>
        <picture>
          <source type="image/avif" srcset="/images/resp/logo-wordmark-480.avif 480w, /images/resp/logo-wordmark-593.avif 593w" sizes="180px">
          <source type="image/webp" srcset="/images/resp/logo-wordmark-480.webp 480w, /images/resp/logo-wordmark-593.webp 593w" sizes="180px">
          <img class="brand-word" src="/images/logo-wordmark.png" alt="MillerBilt Cabinetry" width="593" height="205">
        </picture>
      </a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
        <span class="menu-open">Menu</span>
        <span class="menu-close">Close</span>
      </button>
      <nav class="site-nav" id="site-nav" aria-label="Primary">
        <a href="/#work">Work</a>
        <a href="/areas-we-serve/">Areas</a>
        <a href="/landrum-sc/">Landrum</a>
        <a href="/charleston-sc/">Charleston</a>
        <a class="nav-cta" href="#visit">Schedule</a>
      </nav>
    </div>
  </header>"""


def footer() -> str:
    return f"""  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div class="footer-brand">
        <picture>
          <source type="image/avif" srcset="/images/resp/logo-wordmark-480.avif 480w, /images/resp/logo-wordmark-593.avif 593w" sizes="180px">
          <source type="image/webp" srcset="/images/resp/logo-wordmark-480.webp 480w, /images/resp/logo-wordmark-593.webp 593w" sizes="180px">
          <img src="/images/logo-wordmark.png" alt="MillerBilt Cabinetry" width="593" height="205" loading="lazy" decoding="async">
        </picture>
        <p>Full custom Amish-made cabinetry for homes and workplaces, from Kiawah to Asheville.</p>
        <p><a href="/areas-we-serve/">Areas we serve</a></p>
      </div>
      <div>
        <h2>Landrum</h2>
        <p>Inside Foothills Amish Furniture</p>
        <address>
          106 E. Rutherford St<br>
          Landrum, SC 29356
        </address>
        <p>Monday to Saturday, 10 a.m. to 5 p.m.<br>Sunday closed</p>
        <p><a href="tel:+18644571164">(864) 457-1164</a></p>
        <p><a href="/landrum-sc/">Landrum showroom</a></p>
        <p><a href="{LANDRUM["booking"]}" data-book="landrum">Schedule in Landrum</a></p>
      </div>
      <div>
        <h2>Charleston</h2>
        <p>Independently inside Charleston Amish Furniture</p>
        <address>
          1750 Sam Rittenberg Blvd<br>
          Charleston, SC 29407
        </address>
        <p>Monday to Saturday, 10 a.m. to 6 p.m.<br>Sunday closed</p>
        <p><a href="tel:+18433714636">(843) 371-4636</a></p>
        <p><a href="/charleston-sc/">Charleston showroom</a></p>
        <p><a href="{CHARLESTON["booking"]}" data-book="charleston">Schedule in Charleston</a></p>
      </div>
    </div>
    <div class="wrap footer-base">
      <p>© 2026 MillerBilt Cabinetry. Meetings by appointment.</p>
      <p><a href="/">Home</a></p>
    </div>
  </footer>
  <dialog class="viewer" id="viewer" aria-label="Photograph">
    <div class="viewer-bar">
      <button class="viewer-close" type="button">Close</button>
    </div>
    <figure>
      <img alt="Photograph">
      <figcaption hidden></figcaption>
    </figure>
  </dialog>
  <script src="/js/main.js?v={CSS_VERSION}"></script>"""


def breadcrumbs(items: list[tuple[str, str]]) -> str:
    links = []
    for index, (href, label) in enumerate(items):
        if index == len(items) - 1:
            links.append(f'<span aria-current="page">{esc(label)}</span>')
        else:
            links.append(f'<a href="{esc(href)}">{esc(label)}</a>')
    joined = ' <span aria-hidden="true">/</span> '.join(links)
    return f'    <nav class="breadcrumbs wrap" aria-label="Breadcrumb">{joined}</nav>'


def schema_local(showroom: dict) -> dict:
    description = (
        "Inside Foothills Amish Furniture. Meetings by appointment. Sunday closed."
        if showroom["key"] == "landrum"
        else "Located independently inside Charleston Amish Furniture. This is the MillerBilt cabinetry team's showroom within that store, not ownership of Charleston Amish Furniture. Meetings by appointment. Sunday closed."
    )
    return {
        "@type": ["HomeAndConstructionBusiness", "LocalBusiness"],
        "@id": showroom["schema_id"],
        "name": showroom["name"],
        "url": f"{SITE}{showroom['slug']}",
        "parentOrganization": {"@id": "https://millerbilt.com/#organization"},
        "description": description,
        "telephone": "+1-864-457-1164" if showroom["key"] == "landrum" else "+1-843-371-4636",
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
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            "opens": showroom["opens"],
            "closes": showroom["closes"],
        },
        "potentialAction": {
            "@type": "ReserveAction",
            "name": f"Schedule in {showroom['short']}",
            "target": showroom["booking"],
        },
    }


def json_ld(page: dict) -> str:
    crumbs = [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": "Areas we serve", "item": f"{SITE}/areas-we-serve/"},
    ]
    graph: list[dict] = [
        {
            "@type": "Organization",
            "@id": "https://millerbilt.com/#organization",
            "name": "MillerBilt Cabinetry",
            "url": f"{SITE}/",
        }
    ]
    if page["path"] == "/areas-we-serve/":
        graph.extend([schema_local(LANDRUM), schema_local(CHARLESTON)])
        crumbs = crumbs[:1] + [
            {"@type": "ListItem", "position": 2, "name": "Areas we serve", "item": f"{SITE}/areas-we-serve/"}
        ]
    else:
        showroom = SHOWROOMS[page["hub"]]
        graph.append(schema_local(showroom))
        if page["path"] not in {"/landrum-sc/", "/charleston-sc/"}:
            crumbs.append(
                {
                    "@type": "ListItem",
                    "position": 3,
                    "name": showroom["short"],
                    "item": f"{SITE}{showroom['slug']}",
                }
            )
            crumbs.append(
                {
                    "@type": "ListItem",
                    "position": 4,
                    "name": page.get("place", page["h1"]),
                    "item": f"{SITE}{page['path']}",
                }
            )
        else:
            crumbs.append(
                {
                    "@type": "ListItem",
                    "position": 3,
                    "name": showroom["short"],
                    "item": f"{SITE}{page['path']}",
                }
            )
        graph.append(
            {
                "@type": "Service",
                "name": f"Custom cabinetry for {page.get('place', showroom['short'])}",
                "serviceType": "Custom cabinetry",
                "provider": {"@id": showroom["schema_id"]},
                "areaServed": page.get("place", showroom["short"]),
                "url": f"{SITE}{page['path']}",
                "description": page["description"],
            }
        )
        graph.append(
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": item["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": item["a"]},
                    }
                    for item in page["faqs"]
                ],
            }
        )
    graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
    payload = {"@context": "https://schema.org", "@graph": graph}
    return json.dumps(payload, indent=2)


def visit_card(showroom: dict) -> str:
    appointment = "by appointment only" if showroom["key"] == "charleston" else "by appointment"
    return f"""        <article class="book-card" id="book-{showroom["key"]}">
          <h3>MillerBilt {showroom["short"]}</h3>
          <p class="place">{esc(showroom["place"])}</p>
          <address>
            {esc(showroom["street"])}<br>
            {esc(showroom["city"])}, {showroom["region"]} {showroom["postal"]}
          </address>
          <p class="hours">{esc(showroom["hours"])}<br>{esc(showroom["hours_note"])}</p>
          <p>{esc(showroom["director"])}, {esc(showroom["director_role"])}</p>
          <a class="phone" href="tel:{showroom["phone_tel"]}">{esc(showroom["phone_display"])}</a>
          <a class="directions" href="{esc(showroom["maps"])}" target="_blank" rel="noopener noreferrer">Directions<span class="sr-only"> to the {showroom["short"]} showroom (opens in a new tab)</span></a>
          <a class="btn" href="{esc(showroom["booking"])}" data-book="{showroom["key"]}">Schedule in {showroom["short"]}</a>
          <p class="hours">Meetings are {appointment}.</p>
        </article>"""


def gallery_html(photos: list[dict]) -> str:
    figures = []
    for photo in photos:
        figures.append(
            f"""          <figure class="plate plate-6">
            <a class="plate-open" href="{esc(photo["src"])}">
{picture(photo, "(max-width: 1039px) calc(100vw - 2.4rem), 40rem")}
            </a>
            <figcaption>{esc(photo["caption"])}</figcaption>
          </figure>"""
        )
    return "\n".join(figures)


def faq_html(faqs: list[dict]) -> str:
    blocks = []
    for item in faqs:
        blocks.append(
            f"""          <details class="faq-item">
            <summary>{esc(item["q"])}</summary>
            <p>{esc(item["a"])}</p>
          </details>"""
        )
    return "\n".join(blocks)


def area_links(hub: str) -> str:
    areas = LANDRUM_AREAS if hub == "landrum" else CHARLESTON_AREAS
    items = "\n".join(f'            <li><a href="{href}">{esc(label)}</a></li>' for href, label in areas)
    return f"          <ul class=\"area-list\">\n{items}\n          </ul>"


def head(page: dict) -> str:
    og = page["og_image"]
    canonical = f"{SITE}{page['path']}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page["title"])}</title>
  <meta name="description" content="{esc(page["description"])}">
  <meta name="theme-color" content="#f4efe6">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{canonical}">
  <meta property="og:site_name" content="MillerBilt Cabinetry">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{esc(page["title"])}">
  <meta property="og:description" content="{esc(page["description"])}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE}{og["src"]}">
  <meta property="og:image:alt" content="{esc(og["alt"])}">
  <meta property="og:image:width" content="{og["w"]}">
  <meta property="og:image:height" content="{og["h"]}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(page["title"])}">
  <meta name="twitter:description" content="{esc(page["description"])}">
  <meta name="twitter:image" content="{SITE}{og["src"]}">
  <meta name="twitter:image:alt" content="{esc(og["alt"])}">
  <link rel="icon" href="/images/favicon-96.png" type="image/png" sizes="68x96">
  <link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/outfit-latin.woff2" as="font" type="font/woff2" crossorigin>
  <style>
{FONT_CSS}
  </style>
  <link rel="stylesheet" href="/css/styles.css?v={CSS_VERSION}">
  <script>document.documentElement.classList.add("js");</script>
  <script type="application/ld+json">
{json_ld(page)}
  </script>
</head>"""


def crumb_items(page: dict) -> list[tuple[str, str]]:
    items = [("/", "Home"), ("/areas-we-serve/", "Areas we serve")]
    if page["path"] == "/areas-we-serve/":
        return items
    if page["path"] in {"/landrum-sc/", "/charleston-sc/"}:
        items.append((page["path"], SHOWROOMS[page["hub"]]["short"]))
        return items
    showroom = SHOWROOMS[page["hub"]]
    items.append((showroom["slug"], showroom["short"]))
    items.append((page["path"], page["place"]))
    return items


def render_hub() -> str:
    page = HUB
    landrum_cards = "\n".join(
        f'          <a class="area-card" href="{href}"><span>{esc(label)}</span></a>'
        for href, label in LANDRUM_AREAS
    )
    charleston_cards = "\n".join(
        f'          <a class="area-card" href="{href}"><span>{esc(label)}</span></a>'
        for href, label in CHARLESTON_AREAS
    )
    return f"""{head(page)}
<body id="top">
{header()}
{breadcrumbs(crumb_items(page))}
  <main id="main" tabindex="-1">
    <section class="page-hero wrap">
      <div class="page-hero-copy">
        <p class="eyebrow">{esc(page["eyebrow"])}</p>
        <h1>{esc(page["h1"])}</h1>
        <p class="lede">{esc(page["lede"])}</p>
        <div class="hero-actions">
          <a class="btn" href="/landrum-sc/">Landrum showroom</a>
          <a class="btn btn-ghost" href="/charleston-sc/">Charleston showroom</a>
        </div>
      </div>
      <figure class="page-hero-figure">
{picture(page["hero"], "(max-width: 1039px) 100vw, 46vw", eager=True)}
        <figcaption>{esc(page["hero"]["caption"])}</figcaption>
      </figure>
    </section>

    <section class="section" aria-labelledby="upstate-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">Upstate SC and Western NC</p>
          <h2 id="upstate-title">Meet in Landrum.</h2>
          <p class="lede">The Landrum showroom is inside Foothills Amish Furniture. Michael Holladay is Director of Cabinetry in Landrum. These local pages cover the cities and communities that use that showroom.</p>
        </header>
        <p class="showroom-link"><a href="/landrum-sc/">MillerBilt Cabinetry Landrum Showroom</a></p>
        <div class="area-grid">
{landrum_cards}
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="lowcountry-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">Charleston and the Lowcountry</p>
          <h2 id="lowcountry-title">Meet in Charleston.</h2>
          <p class="lede">The Charleston showroom is by appointment only, located independently inside Charleston Amish Furniture. Lauren Manzin is Director of Cabinetry in Charleston.</p>
        </header>
        <p class="showroom-link"><a href="/charleston-sc/">MillerBilt Cabinetry Charleston Showroom</a></p>
        <div class="area-grid">
{charleston_cards}
        </div>
      </div>
    </section>

    <section class="section visit" id="visit" aria-labelledby="visit-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">Appointments</p>
          <h2 id="visit-title">Schedule a visit.</h2>
          <p class="lede">Meetings are by appointment. If you would rather talk first, call either location. Sunday is closed at both showrooms.</p>
        </header>
        <div class="book-grid">
{visit_card(LANDRUM)}
{visit_card(CHARLESTON)}
        </div>
      </div>
    </section>
  </main>
{footer()}
</body>
</html>
"""


def render_page(page: dict) -> str:
    showroom = SHOWROOMS[page["hub"]]
    sections = []
    for section in page["sections"]:
        paras = "\n".join(f"          <p>{esc(p)}</p>" for p in section["ps"])
        sections.append(
            f"""        <article class="copy-block">
          <h2>{esc(section["h2"])}</h2>
{paras}
        </article>"""
        )
    director = f"""        <article class="director-card">
          <img src="{showroom["director_photo"]}" alt="{esc(showroom["director_alt"])}" width="{showroom["director_w"]}" height="{showroom["director_h"]}" loading="lazy" decoding="async">
          <div>
            <p class="eyebrow">{esc(showroom["director_role"])}</p>
            <h2>{esc(showroom["director"])}</h2>
            <p>Schedule with {esc(showroom["director"])} for this showroom. Meetings are by appointment.</p>
            <a class="btn" href="{esc(showroom["booking"])}" data-book="{showroom["key"]}">Schedule in {showroom["short"]}</a>
          </div>
        </article>"""
    coverage_title = "Service coverage" if page["kind"] == "showroom" else "Nearby showroom and related areas"
    return f"""{head(page)}
<body id="top">
{header()}
{breadcrumbs(crumb_items(page))}
  <main id="main" tabindex="-1">
    <section class="page-hero wrap">
      <div class="page-hero-copy">
        <p class="eyebrow">{esc(page["eyebrow"])}</p>
        <h1>{esc(page["h1"])}</h1>
        <p class="lede">{esc(page["lede"])}</p>
        <div class="hero-actions">
          <a class="btn" href="{esc(showroom["booking"])}" data-book="{showroom["key"]}">Schedule in {showroom["short"]}</a>
          <a class="btn btn-ghost" href="{"/areas-we-serve/" if page["kind"] == "showroom" else showroom["slug"]}">{("Areas we serve" if page["kind"] == "showroom" else showroom["short"] + " showroom")}</a>
        </div>
      </div>
      <figure class="page-hero-figure">
{picture(page["hero"], "(max-width: 1039px) 100vw, 46vw", eager=True)}
        <figcaption>{esc(page["hero"]["caption"])}</figcaption>
      </figure>
    </section>

    <section class="section">
      <div class="wrap copy-stack">
{chr(10).join(sections)}
{director}
      </div>
    </section>

    <section class="section" aria-labelledby="gallery-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">Photographs</p>
          <h2 id="gallery-title">Showroom and installed work.</h2>
        </header>
        <div class="mosaic location-mosaic">
{gallery_html(page["gallery"])}
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="coverage-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">{esc(showroom["short"])} hub</p>
          <h2 id="coverage-title">{coverage_title}</h2>
          <p class="lede">This page is tied to the {showroom["short"]} showroom and {esc(showroom["director"])}'s booking page.</p>
        </header>
{area_links(page["hub"])}
      </div>
    </section>

    <section class="section" aria-labelledby="faq-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">FAQ</p>
          <h2 id="faq-title">Questions about this location.</h2>
        </header>
        <div class="faq-list">
{faq_html(page["faqs"])}
        </div>
      </div>
    </section>

    <section class="section visit" id="visit" aria-labelledby="visit-title">
      <div class="wrap">
        <header class="section-head" data-reveal>
          <p class="eyebrow">Appointments</p>
          <h2 id="visit-title">Schedule a visit.</h2>
        </header>
        <div class="book-grid book-grid-single">
{visit_card(showroom)}
        </div>
      </div>
    </section>
  </main>
{footer()}
</body>
</html>
"""


def write_pages() -> None:
    for page in ALL_PAGES:
        directory = ROOT / page["path"].strip("/")
        directory.mkdir(parents=True, exist_ok=True)
        html_out = render_hub() if page["path"] == "/areas-we-serve/" else render_page(page)
        (directory / "index.html").write_text(html_out, encoding="utf-8")


def sitemap_block(page: dict) -> str:
    photos = [page["og_image"]]
    if page.get("gallery"):
        photos.extend(page["gallery"][:3])
    images = []
    seen = set()
    for photo in photos:
        if photo["src"] in seen:
            continue
        seen.add(photo["src"])
        images.append(
            "    <image:image>\n"
            f"      <image:loc>{SITE}{photo['src']}</image:loc>\n"
            f"      <image:title>{esc(photo['caption'])}</image:title>\n"
            f"      <image:caption>{esc(photo['alt'])}</image:caption>\n"
            "    </image:image>"
        )
    image_xml = "\n".join(images)
    return f"  <url>\n    <loc>{SITE}{page['path']}</loc>\n{image_xml}\n  </url>"


def update_sitemap() -> None:
    path = ROOT / "sitemap.xml"
    text = path.read_text(encoding="utf-8")
    text = re.sub(
        r"  <url>\n    <loc>https://millerbilt.com/(?:areas-we-serve|landrum-sc|charleston-sc|greenville-sc|spartanburg-sc|asheville-nc|hendersonville-nc|tryon-nc|lake-lure-nc|mount-pleasant-sc|kiawah-island-sc|daniel-island-sc|sullivans-island-sc|summerville-sc)/</loc>.*?</url>\n",
        "",
        text,
        flags=re.S,
    )
    blocks = "\n".join(sitemap_block(page) for page in ALL_PAGES)
    text = text.replace("</urlset>", f"{blocks}\n</urlset>")
    path.write_text(text, encoding="utf-8")


def location_llms_lines() -> str:
    lines = [
        "## Location pages",
        "",
        f"Locations hub: {SITE}/areas-we-serve/",
        f"Landrum showroom: {SITE}/landrum-sc/",
        f"Charleston showroom: {SITE}/charleston-sc/",
        "",
        "Upstate SC and Western NC, from Landrum:",
    ]
    for href, label in LANDRUM_AREAS:
        lines.append(f"- {label}: {SITE}{href}")
    lines.append("")
    lines.append("Charleston and the Lowcountry, from Charleston:")
    for href, label in CHARLESTON_AREAS:
        lines.append(f"- {label}: {SITE}{href}")
    return "\n".join(lines)


def update_llms() -> None:
    block = location_llms_lines()
    for name in ("llms.txt", "llms-full.txt"):
        path = ROOT / name
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"\n## Location pages\n.*?(?=\n## |\Z)", "\n", text, flags=re.S)
        if "## More detail" in text:
            text = text.replace("## More detail", f"{block}\n\n## More detail")
        elif "## What not to claim" in text:
            text = text.replace("## What not to claim", f"{block}\n\n## What not to claim")
        else:
            text = text.rstrip() + "\n\n" + block + "\n"
        path.write_text(text, encoding="utf-8")


def main() -> None:
    write_pages()
    update_sitemap()
    update_llms()
    print(f"Wrote {len(ALL_PAGES)} location pages")


if __name__ == "__main__":
    main()
