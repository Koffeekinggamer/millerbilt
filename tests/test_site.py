#!/usr/bin/env python3
"""Validate the published MillerBilt static site."""

from __future__ import annotations

import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://millerbilt.com"

REQUIRED_PAGES = [
    "/",
    "/areas-we-serve/",
    "/landrum-sc/",
    "/charleston-sc/",
    "/greenville-sc/",
    "/spartanburg-sc/",
    "/asheville-nc/",
    "/hendersonville-nc/",
    "/tryon-nc/",
    "/lake-lure-nc/",
    "/mount-pleasant-sc/",
    "/kiawah-island-sc/",
    "/daniel-island-sc/",
    "/sullivans-island-sc/",
    "/summerville-sc/",
]

NEW_PAGES = [path for path in REQUIRED_PAGES if path != "/"]

LANDRUM_BOOKING = "https://calendar.app.google/vaJ4ZSxPxy5kznrv8"
CHARLESTON_BOOKING = "https://calendar.app.google/rnWxmnkiUnAPbouN6"

DASH_RE = re.compile("[\u2013\u2014]")
TEXT_GLOBS = ("*.html", "*.xml", "*.txt", "*.css", "*.js", "*.md")


def page_file(url_path: str) -> Path:
    if url_path == "/":
        return ROOT / "index.html"
    return ROOT / url_path.strip("/") / "index.html"


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.images: list[dict[str, str]] = []
        self.metas: dict[str, str] = {}
        self.canonical = ""
        self.title = ""
        self._in_title = False
        self.json_ld: list[str] = []
        self._in_ld = False
        self._ld_chunks: list[str] = []
        self.h1 = 0
        self.breadcrumbs = False
        self.text_bits: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: (value or "") for key, value in attrs}
        if tag == "title":
            self._in_title = True
        if tag == "a" and data.get("href"):
            self.links.append(data["href"])
        if tag == "img":
            self.images.append(data)
        if tag == "link" and data.get("rel") == "canonical":
            self.canonical = data.get("href", "")
        if tag == "meta":
            if data.get("name"):
                self.metas[data["name"]] = data.get("content", "")
            if data.get("property"):
                self.metas[data["property"]] = data.get("content", "")
        if tag == "script" and data.get("type") == "application/ld+json":
            self._in_ld = True
            self._ld_chunks = []
        if tag == "h1":
            self.h1 += 1
        if tag == "nav" and "breadcrumb" in data.get("aria-label", "").lower():
            self.breadcrumbs = True
        if tag == "link" and data.get("href"):
            self.links.append(data["href"])
        if tag in {"source", "img"} and data.get("src"):
            self.links.append(data["src"])
        if tag == "source" and data.get("srcset"):
            for part in data["srcset"].split(","):
                url = part.strip().split(" ")[0]
                if url:
                    self.links.append(url)
        if tag == "img" and data.get("srcset"):
            for part in data["srcset"].split(","):
                url = part.strip().split(" ")[0]
                if url:
                    self.links.append(url)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_ld:
            self._in_ld = False
            self.json_ld.append("".join(self._ld_chunks))

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        if self._in_ld:
            self._ld_chunks.append(data)
        if data.strip():
            self.text_bits.append(data)


def parse_page(path: Path) -> PageParser:
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def local_target(href: str, page_path: Path) -> Path | None:
    if href.startswith(("mailto:", "tel:", "javascript:")):
        return None
    parsed = urlparse(href)
    if parsed.scheme in {"http", "https"}:
        if parsed.netloc not in {"millerbilt.com", "www.millerbilt.com"}:
            return None
        href_path = parsed.path or "/"
    elif href.startswith("#"):
        return None
    else:
        href_path = parsed.path
        if not href_path:
            return None
        if not href_path.startswith("/"):
            href_path = str((page_path.parent / href_path).resolve().relative_to(ROOT))
            href_path = "/" + href_path.replace("\\", "/")
    href_path = unquote(href_path.split("?")[0])
    if href_path.endswith("/"):
        candidate = ROOT / href_path.strip("/") / "index.html"
        if href_path == "/":
            candidate = ROOT / "index.html"
        return candidate
    candidate = ROOT / href_path.lstrip("/")
    if candidate.is_dir():
        return candidate / "index.html"
    return candidate


def json_types(payload: object) -> set[str]:
    found: set[str] = set()
    if isinstance(payload, dict):
        value = payload.get("@type")
        if isinstance(value, str):
            found.add(value)
        elif isinstance(value, list):
            found.update(str(item) for item in value)
        for child in payload.values():
            found.update(json_types(child))
    elif isinstance(payload, list):
        for child in payload:
            found.update(json_types(child))
    return found


class SiteTests(unittest.TestCase):
    def test_required_pages_exist(self) -> None:
        missing = [path for path in REQUIRED_PAGES if not page_file(path).is_file()]
        self.assertEqual(missing, [], f"Missing pages: {missing}")

    def test_new_pages_have_unique_seo_tags(self) -> None:
        titles: dict[str, str] = {}
        descriptions: dict[str, str] = {}
        for path in NEW_PAGES:
            file_path = page_file(path)
            self.assertTrue(file_path.is_file(), path)
            parsed = parse_page(file_path)
            self.assertTrue(parsed.title.strip(), f"{path} missing title")
            self.assertTrue(parsed.metas.get("description"), f"{path} missing description")
            self.assertEqual(parsed.canonical, f"{SITE}{path}")
            self.assertEqual(parsed.metas.get("og:url"), f"{SITE}{path}")
            self.assertTrue(parsed.metas.get("og:title"), f"{path} missing og:title")
            self.assertTrue(parsed.metas.get("og:description"), f"{path} missing og:description")
            self.assertTrue(parsed.metas.get("og:image"), f"{path} missing og:image")
            self.assertEqual(parsed.h1, 1, f"{path} should have one h1")
            self.assertTrue(parsed.breadcrumbs, f"{path} missing breadcrumb nav")
            titles[path] = parsed.title.strip()
            descriptions[path] = parsed.metas["description"]
        self.assertEqual(len(set(titles.values())), len(titles), titles)
        self.assertEqual(len(set(descriptions.values())), len(descriptions), descriptions)

    def test_new_pages_have_required_schema(self) -> None:
        for path in NEW_PAGES:
            parsed = parse_page(page_file(path))
            self.assertTrue(parsed.json_ld, f"{path} missing JSON-LD")
            types: set[str] = set()
            for block in parsed.json_ld:
                payload = json.loads(block)
                types.update(json_types(payload))
            self.assertIn("BreadcrumbList", types, path)
            self.assertTrue(
                {"LocalBusiness", "HomeAndConstructionBusiness"} & types,
                f"{path} missing LocalBusiness schema: {types}",
            )
            if path != "/areas-we-serve/":
                self.assertIn("FAQPage", types, path)
                self.assertIn("Service", types, path)

    def test_showroom_and_booking_facts(self) -> None:
        landrum = page_file("/landrum-sc/").read_text(encoding="utf-8")
        charleston = page_file("/charleston-sc/").read_text(encoding="utf-8")
        self.assertIn("106 E. Rutherford St", landrum)
        self.assertIn("(864) 457-1164", landrum)
        self.assertIn(LANDRUM_BOOKING, landrum)
        self.assertIn("Michael Holladay", landrum)
        self.assertIn("1750 Sam Rittenberg Blvd", charleston)
        self.assertIn("(843) 371-4636", charleston)
        self.assertIn(CHARLESTON_BOOKING, charleston)
        self.assertIn("Lauren Manzin", charleston)
        self.assertIn("appointment", charleston.lower())
        self.assertIn("independently inside Charleston Amish Furniture", charleston)

        landrum_areas = [
            "/greenville-sc/",
            "/spartanburg-sc/",
            "/asheville-nc/",
            "/hendersonville-nc/",
            "/tryon-nc/",
            "/lake-lure-nc/",
        ]
        charleston_areas = [
            "/mount-pleasant-sc/",
            "/kiawah-island-sc/",
            "/daniel-island-sc/",
            "/sullivans-island-sc/",
            "/summerville-sc/",
        ]
        for path in landrum_areas:
            html = page_file(path).read_text(encoding="utf-8")
            self.assertIn(LANDRUM_BOOKING, html, path)
            self.assertIn("/landrum-sc/", html, path)
        for path in charleston_areas:
            html = page_file(path).read_text(encoding="utf-8")
            self.assertIn(CHARLESTON_BOOKING, html, path)
            self.assertIn("/charleston-sc/", html, path)

    def test_kiawah_showcases_snowy_egret(self) -> None:
        html = page_file("/kiawah-island-sc/").read_text(encoding="utf-8")
        self.assertIn("Snowy Egret", html)
        self.assertGreaterEqual(html.count("snowy-egret-"), 4)

    def test_homepage_discovers_areas_without_city_dump(self) -> None:
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertTrue(
            'href="/areas-we-serve/"' in html or 'href="areas-we-serve/"' in html,
            "homepage should link to the areas hub",
        )
        for path in NEW_PAGES:
            if path == "/areas-we-serve/":
                continue
            self.assertNotIn(f'href="{path}"', html)
            self.assertNotIn(f'href="{path.lstrip("/")}"', html)

    def test_no_em_or_en_dashes_in_published_text(self) -> None:
        offenders: list[str] = []
        for pattern in TEXT_GLOBS:
            for file_path in ROOT.rglob(pattern):
                if ".git" in file_path.parts:
                    continue
                text = file_path.read_text(encoding="utf-8")
                if DASH_RE.search(text):
                    offenders.append(str(file_path.relative_to(ROOT)))
        self.assertEqual(offenders, [])

    def test_images_have_alt_and_exist(self) -> None:
        problems: list[str] = []
        for path in REQUIRED_PAGES:
            file_path = page_file(path)
            parsed = parse_page(file_path)
            for image in parsed.images:
                alt = image.get("alt")
                src = image.get("src", "")
                if alt is None or not alt.strip():
                    problems.append(f"{path} missing alt for {src}")
                if not src:
                    continue
                target = local_target(src, file_path)
                if target is None or not target.is_file():
                    problems.append(f"{path} missing image {src}")
        self.assertEqual(problems, [])

    def test_internal_links_resolve(self) -> None:
        problems: list[str] = []
        ids_by_page: dict[Path, set[str]] = {}
        for path in REQUIRED_PAGES:
            file_path = page_file(path)
            html = file_path.read_text(encoding="utf-8")
            ids_by_page[file_path] = set(re.findall(r'\bid="([^"]+)"', html))
        for path in REQUIRED_PAGES:
            file_path = page_file(path)
            parsed = parse_page(file_path)
            for href in parsed.links:
                if href.startswith("#"):
                    fragment = href[1:]
                    if fragment and fragment not in ids_by_page[file_path]:
                        problems.append(f"{path} missing fragment {href}")
                    continue
                target = local_target(href, file_path)
                if target is None:
                    continue
                if not target.exists():
                    problems.append(f"{path} broken link {href}")
                    continue
                parsed_href = urlparse(href)
                if parsed_href.fragment:
                    html_target = target if target.is_file() else target / "index.html"
                    ids = ids_by_page.get(html_target)
                    if ids is None and html_target.is_file():
                        ids = set(re.findall(r'\bid="([^"]+)"', html_target.read_text(encoding="utf-8")))
                    if ids is not None and parsed_href.fragment not in ids:
                        problems.append(f"{path} missing fragment {href}")
        self.assertEqual(problems, [])

    def test_sitemap_and_llms_cover_new_pages(self) -> None:
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
        llms_full = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        for path in REQUIRED_PAGES:
            loc = f"{SITE}{path}" if path != "/" else f"{SITE}/"
            self.assertIn(loc, sitemap, loc)
            if path != "/":
                self.assertIn(loc, llms, loc)
                self.assertIn(loc, llms_full, loc)

    def test_ownership_wording_stays_accurate(self) -> None:
        banned = [
            "owns Charleston Amish Furniture",
            "owner of Charleston Amish Furniture",
            "ZarSeb",
        ]
        for path in REQUIRED_PAGES:
            text = page_file(path).read_text(encoding="utf-8")
            for phrase in banned:
                self.assertNotIn(phrase, text, f"{path} contains {phrase}")
            self.assertNotRegex(text, r"Judson Miller owns Charleston")


if __name__ == "__main__":
    unittest.main()
