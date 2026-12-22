/*
 * Holiday season gate for MillerBilt Cabinetry.
 * Accents stay active while now is before midnight Eastern Time on
 * 1 January 2027. Query overrides: ?holiday=1 forces the seasonal
 * treatment on, ?holiday=0 forces it off.
 */
(function (root, factory) {
  var api = factory();
  if (typeof module === "object" && module.exports) {
    module.exports = api;
  }
  if (root) {
    root.MillerBiltHoliday = api;
    if (root.document) api.boot();
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  var HOLIDAY_ENDS_AT = "2027-01-01T00:00:00-05:00";
  var GREETING = "Season's Greetings from MillerBilt Cabinetry";

  function readOverride(search) {
    if (search == null) {
      if (typeof location === "undefined") return null;
      search = location.search;
    }
    var raw = String(search || "");
    if (!raw) return null;
    var query = raw.charAt(0) === "?" ? raw.slice(1) : raw;
    var params;
    try {
      params = new URLSearchParams(query);
    } catch (error) {
      return null;
    }
    var value = params.get("holiday");
    if (value === "1") return true;
    if (value === "0") return false;
    return null;
  }

  function isHolidaySeasonActive(now, search) {
    var override = readOverride(search);
    if (override !== null) return override;
    var instant = now instanceof Date ? now : now == null ? new Date() : new Date(now);
    if (isNaN(instant.getTime())) return false;
    return instant.getTime() < new Date(HOLIDAY_ENDS_AT).getTime();
  }

  function sprigSvg() {
    return (
      '<svg class="holiday-sprig" viewBox="0 0 68 22" width="68" height="22" aria-hidden="true" focusable="false">' +
      '<path d="M3 11.5h62" fill="none" stroke="currentColor" stroke-width="0.9" stroke-linecap="round"/>' +
      '<path d="M12 11.5L8.2 5.2M12 11.5L8.6 17.6M20 11.5L16.4 4.6M20 11.5L16.8 18.2M28 11.5L24.6 4.2M28 11.5L25 18.4M36 11.5L32.8 4.4M36 11.5L33.2 18.2M44 11.5L41 5M44 11.5L41.4 17.8M52 11.5L49.4 5.6M52 11.5L49.8 17.4" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linecap="round"/>' +
      '<path d="M16 11.5L13.4 7.4M16 11.5L13.6 15.6M24 11.5L21.6 7M24 11.5L21.8 16M32 11.5L29.8 7.1M32 11.5L30 15.8M40 11.5L37.8 7.3M40 11.5L38.2 15.6M48 11.5L46 7.8M48 11.5L46.2 15.2" fill="none" stroke="currentColor" stroke-width="0.9" stroke-linecap="round"/>' +
      "</svg>"
    );
  }

  function starSvg() {
    return (
      '<svg class="holiday-star" viewBox="0 0 20 20" width="13" height="13" aria-hidden="true" focusable="false">' +
      '<path d="M10 1.6l1.7 6.1 6.1 1.7-6.1 1.7L10 17.2l-1.7-6.1L2.2 9.4l6.1-1.7L10 1.6z" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linejoin="round"/>' +
      "</svg>"
    );
  }

  function botanicalSvg() {
    return (
      '<svg class="holiday-botanical" viewBox="0 0 88 148" width="88" height="148" aria-hidden="true" focusable="false">' +
      '<path d="M46 142c-1-28 1-54 8-78 4-14 12-26 24-36" fill="none" stroke="currentColor" stroke-width="1.15" stroke-linecap="round"/>' +
      '<path d="M50 118L28 108M52 104L30 90M56 88L36 72M60 72L42 54M64 56L50 38M68 42L58 26" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/>' +
      '<path d="M51 116L62 128M54 100L68 112M58 84L74 94M62 68L78 76M66 52L80 58" fill="none" stroke="currentColor" stroke-width="1.05" stroke-linecap="round"/>' +
      '<path d="M40 112L34 104M42 96L34 86M46 80L38 70M50 64L44 54M56 48L50 38" fill="none" stroke="currentColor" stroke-width="0.9" stroke-linecap="round"/>' +
      "</svg>"
    );
  }

  function prefersReducedMotion() {
    try {
      return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    } catch (error) {
      return false;
    }
  }

  function drapedCordPath(count) {
    var width = 240;
    var path = "M0 4.2";
    var i;
    for (i = 0; i < count; i++) {
      var mid = ((i + 0.5) / count) * width;
      var end = ((i + 1) / count) * width;
      var sag = 12.2 + (i % 3) * 0.85;
      path += " Q " + mid.toFixed(2) + " " + sag.toFixed(2) + " " + end.toFixed(2) + " 4.2";
    }
    return path;
  }

  function lightsMarkup() {
    var tones = [
      "brass",
      "champagne",
      "warm",
      "brass",
      "amber",
      "champagne",
      "warm",
      "ruby",
      "brass",
      "champagne",
      "emerald",
      "warm"
    ];
    function bulbMarkup(count, extraClass) {
      var html = "";
      var i;
      for (i = 0; i < count; i++) {
        var left = (((i + 0.5) / count) * 100).toFixed(2);
        var delay = ((i * 0.41) % 5.2).toFixed(2);
        var duration = (3.6 + (i % 5) * 0.38).toFixed(2);
        var hang = 4 + (i % 3);
        var tone = tones[i % tones.length];
        html +=
          '<span class="holiday-bulb holiday-bulb-' +
          tone +
          extraClass +
          '" style="--x:' +
          left +
          "%;--delay:" +
          delay +
          "s;--dur:" +
          duration +
          "s;--hang:" +
          hang +
          'px"></span>';
      }
      return html;
    }

    return (
      '<svg class="holiday-lights-cord" viewBox="0 0 240 22" preserveAspectRatio="none" aria-hidden="true" focusable="false">' +
      '<path class="holiday-lights-cord-wide" d="' +
      drapedCordPath(24) +
      '" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/>' +
      '<path class="holiday-lights-cord-narrow" d="' +
      drapedCordPath(12) +
      '" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/>' +
      "</svg>" +
      bulbMarkup(24, " holiday-bulb-wide") +
      bulbMarkup(12, " holiday-bulb-narrow")
    );
  }

  function removeHolidayNodes() {
    document.querySelectorAll("[data-holiday]").forEach(function (node) {
      node.remove();
    });
  }

  function applyRootState(active) {
    var rootEl = document.documentElement;
    if (!rootEl) return;
    rootEl.classList.toggle("holiday-season", active);
  }

  function mountBar() {
    if (document.querySelector("[data-holiday='bar']")) return;
    var bar = document.createElement("div");
    bar.className = "holiday-bar";
    bar.setAttribute("data-holiday", "bar");
    bar.innerHTML = sprigSvg() + "<p>" + GREETING + "</p>" + starSvg();
    var header = document.querySelector(".site-header");
    if (header && header.parentNode) {
      header.parentNode.insertBefore(bar, header);
    } else {
      document.body.insertBefore(bar, document.body.firstChild);
    }
  }

  function mountHero() {
    var hero = document.querySelector(".hero");
    if (!hero || hero.querySelector("[data-holiday='hero']")) return;
    var layer = document.createElement("div");
    layer.className = "holiday-hero-layer";
    layer.setAttribute("data-holiday", "hero");
    layer.setAttribute("aria-hidden", "true");
    layer.innerHTML =
      '<div class="holiday-hero-accent holiday-hero-accent-start">' +
      botanicalSvg() +
      "</div>" +
      '<div class="holiday-hero-accent holiday-hero-accent-end">' +
      botanicalSvg() +
      "</div>";
    hero.appendChild(layer);

    if (prefersReducedMotion()) return;

    var snow = document.createElement("div");
    snow.className = "holiday-snowfall";
    snow.setAttribute("data-holiday", "snow");
    snow.setAttribute("aria-hidden", "true");
    var flakes = 18;
    var html = "";
    var i;
    for (i = 0; i < flakes; i++) {
      var left = ((i * 17) % 97) + 1.5;
      var delay = ((i * 0.73) % 8).toFixed(2);
      var duration = (11 + (i % 6) * 1.4).toFixed(2);
      var size = (2.4 + (i % 4) * 0.55).toFixed(2);
      var drift = (i % 2 === 0 ? 12 : -10) + (i % 5);
      html +=
        '<span class="holiday-flake" style="--x:' +
        left +
        "%;--delay:" +
        delay +
        "s;--dur:" +
        duration +
        "s;--size:" +
        size +
        "px;--drift:" +
        drift +
        'px"></span>';
    }
    snow.innerHTML = html;
    hero.appendChild(snow);
  }

  function mountFooter() {
    var footer = document.querySelector(".site-footer");
    if (!footer || footer.querySelector("[data-holiday='footer']")) return;
    var mark = document.createElement("div");
    mark.className = "holiday-footer-mark";
    mark.setAttribute("data-holiday", "footer");
    mark.setAttribute("aria-hidden", "true");
    mark.innerHTML = botanicalSvg();
    footer.appendChild(mark);
  }

  function mountLights() {
    if (document.querySelector("[data-holiday='lights']")) return;
    var bar = document.querySelector("[data-holiday='bar']");
    if (!bar) return;
    var lights = document.createElement("div");
    lights.className = "holiday-lights";
    lights.setAttribute("data-holiday", "lights");
    lights.setAttribute("aria-hidden", "true");
    lights.innerHTML = lightsMarkup();
    bar.appendChild(lights);
  }

  function tearDown() {
    applyRootState(false);
    removeHolidayNodes();
  }

  function scheduleExpiry() {
    if (readOverride() === true) return;
    var remaining = new Date(HOLIDAY_ENDS_AT).getTime() - Date.now();
    if (remaining <= 0) {
      tearDown();
      return;
    }
    if (remaining > 2147483647) {
      window.setTimeout(scheduleExpiry, 2147483647);
      return;
    }
    window.setTimeout(function () {
      if (readOverride() === true) return;
      tearDown();
    }, remaining + 25);
  }

  function decorate() {
    if (!document.body) return;
    if (!isHolidaySeasonActive()) {
      tearDown();
      return;
    }
    applyRootState(true);
    mountBar();
    mountLights();
    mountHero();
    mountFooter();
    scheduleExpiry();
  }

  function boot() {
    if (typeof document === "undefined") return;
    applyRootState(isHolidaySeasonActive());
    if (!isHolidaySeasonActive() && document.body) {
      tearDown();
    }
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", decorate);
      return;
    }
    decorate();
  }

  return {
    HOLIDAY_ENDS_AT: HOLIDAY_ENDS_AT,
    GREETING: GREETING,
    isHolidaySeasonActive: isHolidaySeasonActive,
    boot: boot,
    decorate: decorate
  };
});
