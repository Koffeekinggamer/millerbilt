#!/usr/bin/env python3
"""Holiday season gate: Eastern Time cutoff, query override, and page wiring."""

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
HELPER = ROOT / "js" / "holiday.js"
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

    def test_css_styles_the_lights_and_keeps_a_static_glow_when_motion_is_reduced(self) -> None:
        css = (ROOT / "css" / "styles.css").read_text(encoding="utf-8")
        self.assertIn(".holiday-lights", css)
        self.assertIn("holiday-twinkle", css)
        self.assertIn("html.holiday-season .holiday-lights", css)
        self.assertRegex(
            css,
            r"prefers-reduced-motion:\s*reduce[\s\S]*\.holiday-bulb[\s\S]*animation:\s*none",
        )
        self.assertNotRegex(
            css,
            r"prefers-reduced-motion:\s*reduce[\s\S]{0,400}\.holiday-lights[\s\S]{0,80}display:\s*none",
        )

    def test_css_makes_holiday_bulbs_vivid_against_the_cream_header(self) -> None:
        css = (ROOT / "css" / "styles.css").read_text(encoding="utf-8")
        for color in (
            "#FFD15C",
            "#FFBE2E",
            "#E63946",
            "#FF4D5A",
            "#2ECC71",
            "#1FA958",
            "#FF9F1C",
            "#FFF8DC",
        ):
            self.assertIn(color, css, f"missing luminous bulb color {color}")
        self.assertIn("drop-shadow", css)
        self.assertRegex(css, r"\.holiday-bulb::before")
        self.assertRegex(css, r"\.holiday-bulb::after")
        bulb_block = re.search(
            r"html\.holiday-season \.holiday-bulb \{([^}]+)\}",
            css,
        )
        self.assertIsNotNone(bulb_block, "holiday bulb rule should exist")
        width = re.search(r"width:\s*(\d+(?:\.\d+)?)px", bulb_block.group(1))
        height = re.search(r"height:\s*(\d+(?:\.\d+)?)px", bulb_block.group(1))
        self.assertIsNotNone(width)
        self.assertIsNotNone(height)
        self.assertGreaterEqual(float(width.group(1)), 8)
        self.assertGreaterEqual(float(height.group(1)), 11)
        twinkle = re.search(
            r"@keyframes holiday-twinkle \{([\s\S]*?)\n\}",
            css,
        )
        self.assertIsNotNone(twinkle, "twinkle keyframes should exist")
        brightness_values = [
            float(value)
            for value in re.findall(r"brightness\(([0-9.]+)\)", twinkle.group(1))
        ]
        self.assertTrue(brightness_values, "twinkle should vary bulb brightness")
        self.assertGreaterEqual(max(brightness_values) - min(brightness_values), 0.4)
        self.assertIn("pointer-events: none", css)


LAYOUT_SCRIPT = r"""
const { spawn } = require("node:child_process");
const { setTimeout: sleep } = require("node:timers/promises");

const url = process.argv[1];
const width = Number(process.argv[2]);
const height = Number(process.argv[3]);
const port = 9300 + Math.floor(Math.random() * 400);
const profile = `/tmp/millerbilt-holiday-layout-${process.pid}-${port}`;

const chrome = spawn(
  process.env.CHROME_BIN || "google-chrome",
  [
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    `--remote-debugging-port=${port}`,
    `--user-data-dir=${profile}`,
    "about:blank",
  ],
  { stdio: ["ignore", "ignore", "ignore"] }
);

function cdp(ws) {
  let nextId = 1;
  const pending = new Map();
  ws.addEventListener("message", (event) => {
    const msg = JSON.parse(event.data);
    if (msg.id && pending.has(msg.id)) {
      const { resolve, reject } = pending.get(msg.id);
      pending.delete(msg.id);
      if (msg.error) reject(new Error(JSON.stringify(msg.error)));
      else resolve(msg.result);
    }
  });
  return (method, params = {}, sessionId) =>
    new Promise((resolve, reject) => {
      const id = nextId++;
      pending.set(id, { resolve, reject });
      const payload = { id, method, params };
      if (sessionId) payload.sessionId = sessionId;
      ws.send(JSON.stringify(payload));
    });
}

(async () => {
  try {
    let version;
    for (let i = 0; i < 50; i++) {
      try {
        const res = await fetch(`http://127.0.0.1:${port}/json/version`);
        if (res.ok) {
          version = await res.json();
          break;
        }
      } catch {}
      await sleep(100);
    }
    if (!version) throw new Error("Chrome debugger did not start");
    const ws = new WebSocket(version.webSocketDebuggerUrl);
    await new Promise((resolve, reject) => {
      ws.addEventListener("open", resolve);
      ws.addEventListener("error", reject);
    });
    const send = cdp(ws);
    const { targetId } = await send("Target.createTarget", { url: "about:blank" });
    const { sessionId } = await send("Target.attachToTarget", { targetId, flatten: true });
    const session = (method, params) => send(method, params, sessionId);
    await session("Page.enable");
    await session("Runtime.enable");
    await session("Emulation.setDeviceMetricsOverride", {
      width,
      height,
      deviceScaleFactor: 1,
      mobile: width < 760,
    });
    await session("Page.navigate", { url });
    await sleep(900);
    const measured = await session("Runtime.evaluate", {
      expression: `(() => {
        const box = (el) => {
          if (!el) return null;
          const r = el.getBoundingClientRect();
          const style = getComputedStyle(el);
          if (style.display === "none" || r.width === 0 || r.height === 0) return null;
          return { top: r.top, left: r.left, right: r.right, bottom: r.bottom };
        };
        const bulbs = [...document.querySelectorAll(".holiday-bulb")]
          .map(box)
          .filter(Boolean);
        return {
          greeting: box(document.querySelector(".holiday-bar p")),
          brand: box(document.querySelector(".brand")),
          nav: box(document.querySelector(".site-nav")),
          menu: box(document.querySelector(".menu-toggle")),
          bar: box(document.querySelector(".holiday-bar")),
          bulbs,
        };
      })()`,
      returnByValue: true,
    });
    process.stdout.write(JSON.stringify(measured.result.value));
    ws.close();
  } finally {
    chrome.kill("SIGKILL");
  }
})().catch((error) => {
  console.error(error);
  chrome.kill("SIGKILL");
  process.exit(1);
});
"""

GLOW_PAD = 16
MAX_BAR_HEIGHT = {1440: 96, 390: 104}


def rects_overlap(a: dict, b: dict, pad: float = 0) -> bool:
    return not (
        a["right"] + pad <= b["left"]
        or a["left"] - pad >= b["right"]
        or a["bottom"] + pad <= b["top"]
        or a["top"] - pad >= b["bottom"]
    )


def measure_holiday_layout(url: str, width: int, height: int) -> dict:
    if not CHROME:
        raise unittest.SkipTest("Chrome is required to inspect holiday light layout")
    if not shutil.which("node"):
        raise unittest.SkipTest("Node is required to inspect holiday light layout")
    env = os.environ.copy()
    env["CHROME_BIN"] = CHROME
    completed = subprocess.run(
        ["node", "-e", LAYOUT_SCRIPT, url, str(width), str(height)],
        check=False,
        capture_output=True,
        text=True,
        cwd=ROOT,
        env=env,
        timeout=20,
    )
    if completed.returncode != 0:
        raise AssertionError(completed.stderr or completed.stdout or "layout measure failed")
    return json.loads(completed.stdout)


def dump_dom(url: str) -> str:
    if not CHROME:
        raise unittest.SkipTest("Chrome is required to inspect the mounted holiday lights")
    profile = tempfile.mkdtemp(prefix="millerbilt-holiday-")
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
        raise AssertionError("Chrome did not dump the holiday page DOM")
    return html


class HolidayLightsDomTest(unittest.TestCase):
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

    def test_lights_mount_while_the_holiday_season_is_active(self) -> None:
        html = dump_dom(f"{self.base}/?holiday=1")
        self.assertTrue('data-holiday="lights"' in html, "lights should mount while the season is active")
        self.assertTrue("holiday-bulb" in html, "mounted lights should include mini bulbs")
        self.assertTrue('data-holiday="bar"' in html, "greeting bar should stay mounted with the lights")
        self.assertTrue(
            "Season's Greetings from MillerBilt Cabinetry" in html,
            "existing holiday greeting should stay intact",
        )

    def test_lights_are_removed_when_holiday_is_forced_off(self) -> None:
        html = dump_dom(f"{self.base}/?holiday=0")
        self.assertFalse('data-holiday="lights"' in html, "lights should leave when holiday is forced off")
        self.assertFalse("holiday-bulb" in html, "bulbs should leave when holiday is forced off")
        self.assertFalse('data-holiday="bar"' in html, "greeting bar should leave when holiday is forced off")
        self.assertFalse("holiday-season" in html, "holiday season class should leave when forced off")

    def test_lights_are_removed_with_the_other_accents_on_teardown(self) -> None:
        html = dump_dom(f"{self.base}/landrum-sc/?holiday=0")
        self.assertFalse('data-holiday="lights"' in html, "lights should leave on teardown")
        self.assertFalse('data-holiday="hero"' in html, "hero accents should leave on teardown")
        self.assertFalse('data-holiday="snow"' in html, "snowfall should leave on teardown")
        self.assertFalse('data-holiday="footer"' in html, "footer mark should leave on teardown")

    def test_lights_clear_the_greeting_logo_and_nav_at_desktop_and_mobile(self) -> None:
        for width, height in ((1440, 900), (390, 844)):
            layout = measure_holiday_layout(f"{self.base}/?holiday=1", width, height)
            greeting = layout["greeting"]
            brand = layout["brand"]
            bar = layout["bar"]
            bulbs = layout["bulbs"]
            self.assertIsNotNone(greeting, f"{width}px greeting should be visible")
            self.assertIsNotNone(brand, f"{width}px logo should be visible")
            self.assertIsNotNone(bar, f"{width}px holiday bar should be visible")
            self.assertLessEqual(
                bar["bottom"] - bar["top"],
                MAX_BAR_HEIGHT[width],
                f"{width}px holiday bar should stay compact",
            )
            self.assertGreaterEqual(len(bulbs), 12, f"{width}px should mount holiday bulbs")
            for bulb in bulbs:
                self.assertFalse(
                    rects_overlap(bulb, greeting),
                    f"{width}px bulb overlaps the holiday greeting",
                )
                self.assertFalse(
                    rects_overlap(bulb, greeting, GLOW_PAD),
                    f"{width}px bulb glow washes the holiday greeting",
                )
                self.assertFalse(
                    rects_overlap(bulb, brand, GLOW_PAD),
                    f"{width}px bulb glow washes the logo",
                )
                if layout["nav"]:
                    self.assertFalse(
                        rects_overlap(bulb, layout["nav"], GLOW_PAD),
                        f"{width}px bulb glow washes the nav",
                    )
                if layout["menu"]:
                    self.assertFalse(
                        rects_overlap(bulb, layout["menu"], GLOW_PAD),
                        f"{width}px bulb glow washes the menu button",
                    )
                self.assertLessEqual(
                    bulb["bottom"] + GLOW_PAD,
                    bar["bottom"] + 1,
                    f"{width}px bulb glow should stay inside the holiday bar",
                )


if __name__ == "__main__":
    unittest.main()
