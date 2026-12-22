#!/usr/bin/env python3
"""Holiday season gate: Eastern Time cutoff, query override, and page wiring."""

from __future__ import annotations

import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "js" / "holiday.js"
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


def run_helper(expression: str) -> object:
    script = (
        "const holiday = require(%s);\n"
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
        raise AssertionError(completed.stderr or completed.stdout or "holiday helper failed")
    return json.loads(completed.stdout)


class HolidayCutoffTest(unittest.TestCase):
    def test_helper_exports_the_eastern_cutoff(self) -> None:
        self.assertEqual(
            run_helper("holiday.HOLIDAY_ENDS_AT"),
            "2027-01-01T00:00:00-05:00",
        )

    def test_active_on_22_december_2026(self) -> None:
        self.assertTrue(
            run_helper('holiday.isHolidaySeasonActive(new Date("2026-12-22T12:00:00-05:00"))')
        )

    def test_active_through_the_last_second_of_2026_eastern(self) -> None:
        self.assertTrue(
            run_helper('holiday.isHolidaySeasonActive(new Date("2026-12-31T23:59:59-05:00"))')
        )

    def test_inactive_at_midnight_eastern_on_new_years_day(self) -> None:
        self.assertFalse(
            run_helper('holiday.isHolidaySeasonActive(new Date("2027-01-01T00:00:00-05:00"))')
        )

    def test_inactive_after_the_cutoff(self) -> None:
        self.assertFalse(
            run_helper('holiday.isHolidaySeasonActive(new Date("2027-01-01T00:00:01-05:00"))')
        )
        self.assertFalse(
            run_helper('holiday.isHolidaySeasonActive(new Date("2027-06-15T09:00:00-04:00"))')
        )

    def test_query_override_can_force_either_state(self) -> None:
        after = 'new Date("2027-01-02T12:00:00-05:00")'
        during = 'new Date("2026-12-22T12:00:00-05:00")'
        self.assertTrue(run_helper(f"holiday.isHolidaySeasonActive({after}, '?holiday=1')"))
        self.assertFalse(run_helper(f"holiday.isHolidaySeasonActive({during}, '?holiday=0')"))
        self.assertTrue(run_helper(f"holiday.isHolidaySeasonActive({during}, '?holiday=1')"))
        self.assertFalse(run_helper(f"holiday.isHolidaySeasonActive({after}, '?holiday=0')"))

    def test_unknown_query_values_fall_back_to_the_date_check(self) -> None:
        during = 'new Date("2026-12-22T12:00:00-05:00")'
        after = 'new Date("2027-01-02T12:00:00-05:00")'
        self.assertTrue(run_helper(f"holiday.isHolidaySeasonActive({during}, '?holiday=maybe')"))
        self.assertFalse(run_helper(f"holiday.isHolidaySeasonActive({after}, '')"))


class HolidayPagesTest(unittest.TestCase):
    def test_every_page_loads_the_holiday_helper_before_paint(self) -> None:
        for path in PAGES:
            html = path.read_text(encoding="utf-8")
            prefix = "" if path == ROOT / "index.html" else "../"
            needle = f'{prefix}js/holiday.js'
            self.assertIn(needle, html, f"{path} missing holiday helper")
            helper_at = html.find(needle)
            body_at = html.find("<body")
            self.assertGreater(body_at, helper_at, f"{path} should load holiday.js in the head")

    def test_holiday_copy_avoids_em_and_en_dashes(self) -> None:
        text = HELPER.read_text(encoding="utf-8")
        for dash in DASHES:
            self.assertNotIn(dash, text)
        self.assertIn("Season's Greetings from MillerBilt Cabinetry", text)

    def test_css_gates_holiday_rules_and_respects_reduced_motion(self) -> None:
        css = (ROOT / "css" / "styles.css").read_text(encoding="utf-8")
        self.assertIn("html.holiday-season", css)
        self.assertIn("prefers-reduced-motion: reduce", css)
        self.assertIn(".holiday-snowfall", css)
        self.assertIn("pointer-events: none", css)


if __name__ == "__main__":
    unittest.main()
