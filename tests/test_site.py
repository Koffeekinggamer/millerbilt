#!/usr/bin/env python3
"""Public-site checks for MillerBilt location and service-area pages."""

from __future__ import annotations

import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://millerbilt.com"

PAGES = {
    "/areas-we-serve/": ROOT / "areas-we-serve" / "index.html",
    "/landrum-sc/": ROOT / "landrum-sc" / "index.html",
    "/charleston-sc/": ROOT / "charleston-sc" / "index.html",
    "/greenville-sc/": ROOT / "greenville-sc" / "index.html",
    "/spartanburg-sc/": ROOT / "spartanburg-sc" / "index.html",
    "/asheville-nc/": ROOT / "asheville-nc" / "index.html",
    "/hendersonville-nc/": ROOT / "hendersonville-nc" / "index.html",
    "/tryon-nc/": ROOT / "tryon-nc" / "index.html",
    "/lake-lure-nc/": ROOT / "lake-lure-nc" / "index.html",
    "/mount-pleasant-sc/": ROOT / "mount-pleasant-sc" / "index.html",
    "/kiawah-island-sc/": ROOT / "kiawah-island-sc" / "index.html",
    "/daniel-island-sc/": ROOT / "daniel-island-sc" / "index.html",
    "/sullivans-island-sc/": ROOT / "sullivans-island-sc" / "index.html",
    "/summerville-sc/": ROOT / "summerville-sc" / "index.html",
}

LANDRUM_BOOKING = "https://calendar.app.google/vaJ4ZSxPxy5kznrv8"
CHARLESTON_BOOKING = "https://calendar.app.google/rnWxmnkiUnAPbouN6"
DASHES = ("\u2014", "\u2013")
FORBIDDEN = (
    "ZarSeb owns",
    "Judson owns Charleston Amish",
    "Judson Miller owns Charleston Amish",
    "five-star",
    "5-star",
    "What our clients say",
)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self.metas: dict[str, str] = {}
        self.links: list[dict[str, str]] = []
        self.images: list[dict[str, str]] = []
        self.anchors: list[dict[str, str]] = []
        self.json_ld: list[str] = []
        self._in_json = False
        self._json_chunks: list[str] = []
        self.h1 = 0
        self.breadcrumbs = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: (value or "") for key, value in attrs}
        if tag == "title":
            self._in_title = True
        if tag == "meta":
            key = data.get("name") or data.get("property")
            if key:
                self.metas[key] = data.get("content", "")
        if tag == "link":
            self.links.append(data)
        if tag == "img":
            self.images.append(data)
        if tag == "a":
            self.anchors.append(data)
        if tag == "script" and data.get("type") == "application/ld+json":
            self._in_json = True
            self._json_chunks = []
        if tag == "h1":
            self.h1 += 1
        if tag == "nav" and "breadcrumb" in data.get("aria-label", "").lower():
            self.breadcrumbs = True
        if tag == "ol" and "breadcrumb" in data.get("class", "").lower():
            self.breadcrumbs = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_json:
            self.json_ld.append("".join(self._json_chunks))
            self._in_json = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        if self._in_json:
            self._json_chunks.append(data)


def parse_page(path: Path) -> tuple[str, PageParser]:
    html = path.read_text(encoding="utf-8")
    parser = PageParser()
    parser.feed(html)
    return html, parser


def local_target(page_url: str, href: str) -> Path | None:
    if not href or href.startswith(("mailto:", "tel:", "https://", "http://")):
        return None
    if href.startswith("#"):
        return None
    parsed = urlparse(href)
    path = parsed.path
    if path.startswith("/"):
        rel = path.lstrip("/")
    else:
        base = Path(page_url.lstrip("/"))
        if page_url.endswith("/"):
            rel = str((Path(page_url.lstrip("/")) / path).as_posix())
        else:
            rel = str((base.parent / path).as_posix())
        rel = str(Path(rel))
    candidate = ROOT / rel
    if path.endswith("/") or candidate.is_dir():
        return candidate / "index.html" if candidate.is_dir() or path.endswith("/") else candidate
    if candidate.suffix:
        return candidate
    if (ROOT / rel / "index.html").exists():
        return ROOT / rel / "index.html"
    return candidate


class LocationPagesTest(unittest.TestCase):
    def test_every_location_page_exists_at_a_clean_url(self) -> None:
        missing = [url for url, path in PAGES.items() if not path.is_file()]
        self.assertEqual(missing, [], f"Missing pages: {missing}")

    def test_each_page_has_unique_seo_tags_and_one_h1(self) -> None:
        titles = []
        descriptions = []
        for url, path in PAGES.items():
            html, page = parse_page(path)
            self.assertTrue(page.title.strip(), f"{url} missing title")
            self.assertEqual(page.h1, 1, f"{url} should have one h1")
            description = page.metas.get("description", "")
            self.assertGreater(len(description), 70, f"{url} description too short")
            canonical = next((link.get("href") for link in page.links if link.get("rel") == "canonical"), "")
            self.assertEqual(canonical, f"{SITE}{url}")
            self.assertEqual(page.metas.get("og:url"), f"{SITE}{url}")
            self.assertTrue(page.metas.get("og:title"))
            self.assertTrue(page.metas.get("og:description"))
            self.assertTrue(page.metas.get("og:image"))
            self.assertTrue(page.breadcrumbs, f"{url} missing breadcrumbs")
            titles.append(page.title.strip())
            descriptions.append(description)
        self.assertEqual(len(titles), len(set(titles)), "Titles must be unique")
        self.assertEqual(len(descriptions), len(set(descriptions)), "Descriptions must be unique")

    def test_json_ld_is_valid_and_covers_local_schema(self) -> None:
        for url, path in PAGES.items():
            _, page = parse_page(path)
            self.assertTrue(page.json_ld, f"{url} missing JSON-LD")
            types: set[str] = set()
            for block in page.json_ld:
                data = json.loads(block)
                nodes = data.get("@graph", [data])
                for node in nodes:
                    node_type = node.get("@type")
                    if isinstance(node_type, list):
                        types.update(node_type)
                    elif node_type:
                        types.add(node_type)
            self.assertIn("BreadcrumbList", types, f"{url} missing BreadcrumbList")
            self.assertTrue(
                types & {"HomeAndConstructionBusiness", "LocalBusiness", "Service"},
                f"{url} missing local business or service schema",
            )
            if url != "/areas-we-serve/":
                self.assertIn("FAQPage", types, f"{url} missing FAQPage")

    def test_images_exist_and_have_alt_text(self) -> None:
        for url, path in PAGES.items():
            _, page = parse_page(path)
            self.assertTrue(page.images, f"{url} has no images")
            for image in page.images:
                src = image.get("src", "")
                alt = image.get("alt")
                self.assertIsNotNone(alt, f"{url} image missing alt: {src}")
                self.assertTrue(str(alt).strip(), f"{url} image has empty alt: {src}")
                if not src:
                    continue
                target = local_target(url, src)
                self.assertIsNotNone(target, f"{url} could not resolve image {src}")
                self.assertTrue(target.is_file(), f"{url} missing image {src}")

    def test_internal_links_resolve(self) -> None:
        html_pages = [ROOT / "index.html", *PAGES.values()]
        for path in html_pages:
            url = "/" if path == ROOT / "index.html" else f"/{path.parent.name}/"
            _, page = parse_page(path)
            for anchor in page.anchors:
                href = anchor.get("href", "")
                target = local_target(url, href)
                if target is None:
                    continue
                self.assertTrue(target.exists(), f"{url} broken link {href}")

    def test_booking_buttons_use_the_published_calendar_links(self) -> None:
        landrum_pages = [
            "/landrum-sc/",
            "/greenville-sc/",
            "/spartanburg-sc/",
            "/asheville-nc/",
            "/hendersonville-nc/",
            "/tryon-nc/",
            "/lake-lure-nc/",
        ]
        charleston_pages = [
            "/charleston-sc/",
            "/mount-pleasant-sc/",
            "/kiawah-island-sc/",
            "/daniel-island-sc/",
            "/sullivans-island-sc/",
            "/summerville-sc/",
        ]
        for url in landrum_pages:
            html, page = parse_page(PAGES[url])
            hrefs = [anchor.get("href", "") for anchor in page.anchors]
            self.assertIn(LANDRUM_BOOKING, hrefs, f"{url} missing Landrum booking link")
            self.assertIn("(864) 457-1164", html)
            self.assertIn("106 E. Rutherford St", html)
        for url in charleston_pages:
            html, page = parse_page(PAGES[url])
            hrefs = [anchor.get("href", "") for anchor in page.anchors]
            self.assertIn(CHARLESTON_BOOKING, hrefs, f"{url} missing Charleston booking link")
            self.assertIn("(843) 371-4636", html)
            self.assertIn("1750 Sam Rittenberg Blvd", html)

    def test_kiawah_page_shows_snowy_egret_photographs(self) -> None:
        html, _ = parse_page(PAGES["/kiawah-island-sc/"])
        self.assertIn("snowy-egret-", html)
        self.assertIn("Snowy Egret", html)

    def test_showroom_pages_use_real_showroom_photography(self) -> None:
        landrum, _ = parse_page(PAGES["/landrum-sc/"])
        charleston, _ = parse_page(PAGES["/charleston-sc/"])
        self.assertIn("landrum-showroom-", landrum)
        self.assertIn("charleston-showroom-", charleston)

    def test_copy_avoids_em_dashes_en_dashes_and_forbidden_claims(self) -> None:
        files = [
            ROOT / "index.html",
            ROOT / "llms.txt",
            ROOT / "llms-full.txt",
            ROOT / "sitemap.xml",
            *PAGES.values(),
        ]
        for path in files:
            text = path.read_text(encoding="utf-8")
            for dash in DASHES:
                self.assertNotIn(dash, text, f"{path.name} contains a forbidden dash")
        for path in [ROOT / "index.html", *PAGES.values()]:
            text = path.read_text(encoding="utf-8")
            for phrase in FORBIDDEN:
                self.assertNotIn(phrase, text, f"{path.name} contains forbidden claim: {phrase}")

    def test_charleston_wording_matches_the_homepage(self) -> None:
        html, _ = parse_page(PAGES["/charleston-sc/"])
        self.assertIn("Located independently inside Charleston Amish Furniture", html)
        self.assertNotIn("Judson owns Charleston", html)

    def test_sitemap_and_llms_files_cover_every_new_page(self) -> None:
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        tree = ElementTree.fromstring(sitemap)
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = {node.text for node in tree.findall("sm:url/sm:loc", ns)}
        llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
        llms_full = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        for url in PAGES:
            absolute = f"{SITE}{url}"
            self.assertIn(absolute, locs, f"sitemap missing {absolute}")
            self.assertIn(absolute, llms, f"llms.txt missing {absolute}")
            self.assertIn(absolute, llms_full, f"llms-full.txt missing {absolute}")

    def test_homepage_links_to_the_locations_hub(self) -> None:
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="/areas-we-serve/"', html)
        self.assertIn('href="/landrum-sc/"', html)
        self.assertIn('href="/charleston-sc/"', html)

    def test_service_area_copy_is_locally_specific(self) -> None:
        expected = {
            "/greenville-sc/": "Greenville",
            "/spartanburg-sc/": "Spartanburg",
            "/asheville-nc/": "Asheville",
            "/hendersonville-nc/": "Hendersonville",
            "/tryon-nc/": "Tryon",
            "/lake-lure-nc/": "Lake Lure",
            "/mount-pleasant-sc/": "Mount Pleasant",
            "/kiawah-island-sc/": "Kiawah",
            "/daniel-island-sc/": "Daniel Island",
            "/sullivans-island-sc/": "Sullivan",
            "/summerville-sc/": "Summerville",
        }
        bodies = {}
        for url, needle in expected.items():
            html, _ = parse_page(PAGES[url])
            self.assertIn(needle, html)
            main = re.search(r"<main[\s\S]*?</main>", html)
            self.assertIsNotNone(main, f"{url} missing main")
            text = re.sub(r"<[^>]+>", " ", main.group(0))
            words = re.findall(r"[A-Za-z']+", text)
            self.assertGreater(len(words), 450, f"{url} copy is too thin")
            bodies[url] = text
        urls = list(bodies)
        for index, left in enumerate(urls):
            for right in urls[index + 1 :]:
                left_words = set(re.findall(r"[A-Za-z']+", bodies[left].lower()))
                right_words = set(re.findall(r"[A-Za-z']+", bodies[right].lower()))
                overlap = len(left_words & right_words) / max(1, len(left_words | right_words))
                self.assertLess(overlap, 0.88, f"{left} and {right} look too similar")


if __name__ == "__main__":
    unittest.main()
