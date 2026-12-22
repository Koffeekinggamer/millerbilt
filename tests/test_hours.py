#!/usr/bin/env python3
"""Recurring annual holiday hours: Eastern Time windows, notices, and revert."""

from __future__ import annotations

import json
import os
import re
import shutil
import signal
import subprocess
import tempfile
import threading
import unittest
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "js" / "store-hours.js"
HOLIDAY = ROOT / "js" / "holiday.js"
CHROME = shutil.which("google-chrome") or shutil.which("google-chrome-stable") or shutil.which("chromium")
PAGES = [
    ROOT / "index.html",
    ROOT / "areas-we-serve" / "index.html",
    ROOT / "landrum-sc" / "index.html",
    ROOT / "charleston-sc" / "index.html",
    ROOT / "greenville-sc" / "index.html",
    ROOT / "spartanburg-sc" / "index.html",
    ROOT / "asheville-nc" / "index.html",
    ROOT / "hendersonville-nc" / "index.html",
    ROOT / "tryon-nc" / "index.html",
    ROOT / "lake-lure-nc" / "index.html",
    ROOT / "mount-pleasant-sc" / "index.html",
    ROOT / "kiawah-island-sc" / "index.html",
    ROOT / "daniel-island-sc" / "index.html",
    ROOT / "sullivans-island-sc" / "index.html",
    ROOT / "summerville-sc" / "index.html",
]
DASHES = ("\u2014", "\u2013")
LANDRUM_HOURS = "Monday to Saturday, 10 a.m. to 5 p.m."
CHARLESTON_HOURS = "Monday to Saturday, 10 a.m. to 6 p.m."
CHRISTMAS_2026_NOTICE = (
    "Holiday hours: Closed Dec 24 through Dec 26 for Christmas. "
    "Reopening Monday, Dec 28 at 10 a.m."
)


def run_helper(expression: str) -> object:
    script = (
        "const hours = require(%s);\n"
        "const result = %s;\n"
        "process.stdout.write(JSON.stringify(result));\n"
    ) % (json.dumps(str(HELPER)), expression)
    completed = subprocess.run(
        ["node", "-e", script],
        check=False,
        capture_output=True,
        text=True,
        cwd=ROOT,
    )
    if completed.returncode != 0:
        raise AssertionError(completed.stderr or completed.stdout or "store hours helper failed")
    return json.loads(completed.stdout)


def notice(stamp: str, search: str = "") -> object:
    extra = f", {json.dumps(search)}" if search else ""
    return run_helper(f"hours.holidayNotice(new Date({json.dumps(stamp)}){extra})")


def closed(stamp: str) -> object:
    return run_helper(f"hours.isClosedDate(hours.easternClock(new Date({json.dumps(stamp)})).ymd)")


class StoreHoursCalendarTest(unittest.TestCase):
    """Seam: holidayNotice, isClosedDate, easternClock, specialOpeningHours.

    These are the public hours answers the visit cards, footer, location
    pages, and JSON-LD all read. Tests pass a Date and read the returned copy.
    Catches leftover holiday notices after a window ends, an open Christmas
    2026 Saturday, and stale prior-year schema dates.
    Misses pixel layout of the hours cards, which screenshots cover.
    """

    def test_regular_non_holiday_week_has_no_holiday_notice(self) -> None:
        tuesday = "2026-10-13T12:00:00-04:00"
        self.assertIsNone(notice(tuesday))
        self.assertFalse(closed(tuesday))
        self.assertEqual(
            run_helper("hours.STANDARD_HOURS.landrum"),
            LANDRUM_HOURS,
        )
        self.assertEqual(
            run_helper("hours.STANDARD_HOURS.charleston"),
            CHARLESTON_HOURS,
        )

    def test_thanksgiving_week_2026_shows_the_fourth_thursday_notice(self) -> None:
        monday = "2026-11-23T12:00:00-05:00"
        thanksgiving = "2026-11-26T12:00:00-05:00"
        next_monday = "2026-11-30T12:00:00-05:00"
        self.assertIn("Thanksgiving", notice(monday) or "")
        self.assertIn("Nov 26", notice(monday) or "")
        self.assertTrue(closed(thanksgiving))
        self.assertFalse(closed("2026-11-27T12:00:00-05:00"))
        self.assertIsNone(notice(next_monday))
        for dash in DASHES:
            self.assertNotIn(dash, notice(monday) or "")

    def test_thanksgiving_week_2027_uses_that_years_fourth_thursday(self) -> None:
        thanksgiving = "2027-11-25T12:00:00-05:00"
        monday = "2027-11-22T12:00:00-05:00"
        next_monday = "2027-11-29T12:00:00-05:00"
        self.assertTrue(closed(thanksgiving))
        self.assertIn("Thanksgiving", notice(monday) or "")
        self.assertIn("Nov 25", notice(monday) or "")
        self.assertIsNone(notice(next_monday))

    def test_christmas_2026_on_december_22_shows_the_24_through_26_closure(self) -> None:
        self.assertEqual(notice("2026-12-22T12:00:00-05:00"), CHRISTMAS_2026_NOTICE)
        self.assertFalse(closed("2026-12-22T12:00:00-05:00"))
        self.assertFalse(closed("2026-12-23T12:00:00-05:00"))

    def test_christmas_2026_is_closed_december_24_through_26(self) -> None:
        for stamp in (
            "2026-12-24T12:00:00-05:00",
            "2026-12-25T12:00:00-05:00",
            "2026-12-26T12:00:00-05:00",
        ):
            self.assertTrue(closed(stamp), stamp)
            self.assertEqual(notice(stamp), CHRISTMAS_2026_NOTICE)

    def test_december_28_2026_transitions_to_new_years_week(self) -> None:
        notice_text = notice("2026-12-28T00:00:00-05:00") or ""
        self.assertNotIn("Christmas", notice_text)
        self.assertIn("New Year's Day", notice_text)
        self.assertIn("Jan 1", notice_text)
        self.assertFalse(closed("2026-12-28T10:00:00-05:00"))

    def test_new_years_day_2027_is_closed_and_january_2_reverts(self) -> None:
        new_year = "2027-01-01T12:00:00-05:00"
        jan2 = "2027-01-02T10:00:00-05:00"
        self.assertTrue(closed(new_year))
        self.assertIn("New Year's Day", notice(new_year) or "")
        self.assertIsNone(notice(jan2))
        self.assertFalse(closed(jan2))

    def test_christmas_closures_recur_on_december_24_and_25(self) -> None:
        self.assertTrue(closed("2027-12-24T12:00:00-05:00"))
        self.assertTrue(closed("2027-12-25T12:00:00-05:00"))
        self.assertFalse(closed("2027-12-26T12:00:00-05:00"))
        later = notice("2028-12-26T12:00:00-05:00") or ""
        self.assertEqual(later, "Holiday hours: Closed Dec 24 and Dec 25 for Christmas.")
        self.assertNotIn("Reopening", later)

    def test_hours_date_query_overrides_the_clock_without_touching_holiday_accents(self) -> None:
        real_now = "2026-10-13T12:00:00-04:00"
        self.assertEqual(
            notice(real_now, "?hoursDate=2026-12-22"),
            CHRISTMAS_2026_NOTICE,
        )
        self.assertIsNone(notice(real_now, "?hoursDate=2027-01-02"))
        holiday = subprocess.run(
            [
                "node",
                "-e",
                (
                    "const holiday = require(%s);\n"
                    "process.stdout.write(JSON.stringify({\n"
                    "  forcedOff: holiday.isHolidaySeasonActive(new Date('2026-12-22T12:00:00-05:00'), '?holiday=0&hoursDate=2026-12-22'),\n"
                    "  forcedOn: holiday.isHolidaySeasonActive(new Date('2027-01-02T12:00:00-05:00'), '?holiday=1&hoursDate=2027-01-02')\n"
                    "}));\n"
                )
                % json.dumps(str(HOLIDAY)),
            ],
            check=False,
            capture_output=True,
            text=True,
            cwd=ROOT,
        )
        self.assertEqual(holiday.returncode, 0, holiday.stderr)
        payload = json.loads(holiday.stdout)
        self.assertFalse(payload["forcedOff"])
        self.assertTrue(payload["forcedOn"])

    def test_json_ld_special_hours_omit_stale_prior_year_dates(self) -> None:
        special = run_helper(
            "hours.specialOpeningHours(new Date('2026-12-22T12:00:00-05:00'))"
        )
        dates = [row["validFrom"] for row in special]
        for date in ("2026-11-26", "2026-12-24", "2026-12-25", "2026-12-26", "2027-01-01"):
            self.assertIn(date, dates)
        self.assertTrue(all(date >= "2026-01-01" for date in dates))
        self.assertFalse(any(date.startswith("2025-") for date in dates))
        later = run_helper(
            "hours.specialOpeningHours(new Date('2028-03-01T12:00:00-05:00'))"
        )
        later_dates = [row["validFrom"] for row in later]
        self.assertFalse(any(date.startswith("2026-") or date.startswith("2027-") for date in later_dates))
        self.assertIn("2028-11-23", later_dates)
        self.assertIn("2028-12-24", later_dates)
        self.assertIn("2029-01-01", later_dates)


class StoreHoursPagesTest(unittest.TestCase):
    def test_every_page_loads_the_store_hours_helper(self) -> None:
        for path in PAGES:
            html = path.read_text(encoding="utf-8")
            prefix = "" if path == ROOT / "index.html" else "../"
            self.assertIn(f"{prefix}js/store-hours.js", html, f"{path} missing store hours helper")

    def test_hours_copy_avoids_em_and_en_dashes(self) -> None:
        text = HELPER.read_text(encoding="utf-8")
        for dash in DASHES:
            self.assertNotIn(dash, text)

    def test_standard_hours_structure_stays_on_the_homepage(self) -> None:
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("Monday to Saturday, 10 a.m. to 5 p.m.<br>Sunday closed.", html)
        self.assertIn("Monday to Saturday, 10 a.m. to 6 p.m.<br>Sunday closed.", html)
        self.assertIn("Monday to Saturday, 10 a.m. to 5 p.m.<br>Sunday closed</p>", html)
        self.assertIn("Monday to Saturday, 10 a.m. to 6 p.m.<br>Sunday closed</p>", html)


def dump_dom(url: str) -> str:
    if not CHROME:
        raise unittest.SkipTest("Chrome is required to inspect painted holiday hours")
    profile = tempfile.mkdtemp(prefix="millerbilt-hours-")
    command = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--user-data-dir={profile}",
        "--remote-debugging-port=0",
        "--virtual-time-budget=2500",
        "--dump-dom",
        url,
    ]
    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
        start_new_session=True,
    )
    try:
        html, _ = process.communicate(timeout=12)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        html, _ = process.communicate()
    if "<html" not in (html or "").lower():
        raise AssertionError("Chrome did not dump the hours page DOM")
    return html


class StoreHoursDomTest(unittest.TestCase):
    server: ThreadingHTTPServer
    thread: threading.Thread
    base: str

    @classmethod
    def setUpClass(cls) -> None:
        class QuietHandler(SimpleHTTPRequestHandler):
            def log_message(self, format: str, *args: object) -> None:
                return

        handler = lambda *args, **kwargs: QuietHandler(  # noqa: E731
            *args, directory=str(ROOT), **kwargs
        )
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        host, port = cls.server.server_address[:2]
        cls.base = f"http://{host}:{port}"

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()

    def test_christmas_2026_notice_paints_on_home_and_landrum(self) -> None:
        for path in ("/?hoursDate=2026-12-22", "/landrum-sc/?hoursDate=2026-12-22"):
            html = dump_dom(f"{self.base}{path}")
            self.assertIn(CHRISTMAS_2026_NOTICE, html, path)
            self.assertIn(LANDRUM_HOURS, html, path)
            self.assertIn(CHARLESTON_HOURS, html, path)
            self.assertGreaterEqual(html.count("data-holiday-hours-notice"), 4, path)

    def test_january_2_reverts_with_no_holiday_hours_notice(self) -> None:
        html = dump_dom(f"{self.base}/?hoursDate=2027-01-02")
        self.assertNotIn("Holiday hours:", html)
        self.assertNotIn("data-holiday-hours-notice", html)
        self.assertIn("Monday to Saturday, 10 a.m. to 5 p.m.<br>Sunday closed.", html)
        self.assertIn("Monday to Saturday, 10 a.m. to 6 p.m.<br>Sunday closed.", html)
        self.assertNotRegex(html, r'data-holiday-hours-notice[^>]*>\s*</')

    def test_regular_week_keeps_standard_hours_and_holiday_query_still_works(self) -> None:
        html = dump_dom(f"{self.base}/?hoursDate=2026-10-13&holiday=1")
        self.assertNotIn("Holiday hours:", html)
        self.assertIn("Monday to Saturday, 10 a.m. to 5 p.m.<br>Sunday closed.", html)
        self.assertIn("Monday to Saturday, 10 a.m. to 6 p.m.<br>Sunday closed.", html)
        self.assertIn('data-holiday="lights"', html)
        forced_off = dump_dom(f"{self.base}/?hoursDate=2026-12-22&holiday=0")
        self.assertIn(CHRISTMAS_2026_NOTICE, forced_off)
        self.assertNotIn('data-holiday="lights"', forced_off)

    def test_painted_json_ld_uses_current_holiday_closures(self) -> None:
        html = dump_dom(f"{self.base}/?hoursDate=2026-12-22")
        blocks = re.findall(
            r'<script type="application/ld\+json">([\s\S]*?)</script>',
            html,
        )
        self.assertTrue(blocks)
        payload = json.loads(blocks[0])
        graph = payload.get("@graph", [payload])
        special_dates = []
        for node in graph:
            for row in node.get("specialOpeningHoursSpecification") or []:
                special_dates.append(row.get("validFrom"))
        self.assertIn("2026-12-24", special_dates)
        self.assertIn("2026-12-26", special_dates)
        self.assertIn("2027-01-01", special_dates)
        self.assertFalse(any(str(date).startswith("2025-") for date in special_dates))


if __name__ == "__main__":
    unittest.main()
