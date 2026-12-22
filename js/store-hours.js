/*
 * Recurring annual showroom hours for MillerBilt Cabinetry.
 * Thanksgiving: closed the fourth Thursday of November; notices run that week.
 * Christmas: closed December 24 and 25 every year, plus December 26 in 2026.
 * New Year's Day: closed January 1 every year; notices run December 28 through January 1.
 * Visible holiday hours revert on their own when each window ends.
 * Query override: ?hoursDate=YYYY-MM-DD paints that Eastern calendar day.
 */
(function (root, factory) {
  var api = factory();
  if (typeof module === "object" && module.exports) {
    module.exports = api;
  }
  if (root) {
    root.MillerBiltHours = api;
    if (root.document) api.boot();
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  var TIME_ZONE = "America/New_York";
  var DAY_NAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var WEEKDAY_INDEX = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
  var STANDARD_HOURS = {
    landrum: "Monday to Saturday, 10 a.m. to 5 p.m.",
    charleston: "Monday to Saturday, 10 a.m. to 6 p.m."
  };

  function pad2(n) {
    return String(n).padStart(2, "0");
  }

  function addDays(ymd, days) {
    var parts = ymd.split("-").map(Number);
    var utc = new Date(Date.UTC(parts[0], parts[1] - 1, parts[2] + days));
    return utc.getUTCFullYear() + "-" + pad2(utc.getUTCMonth() + 1) + "-" + pad2(utc.getUTCDate());
  }

  function weekdayOf(ymd) {
    var parts = ymd.split("-").map(Number);
    return new Date(Date.UTC(parts[0], parts[1] - 1, parts[2])).getUTCDay();
  }

  function mondayOfWeek(ymd) {
    var weekday = weekdayOf(ymd);
    return addDays(ymd, weekday === 0 ? -6 : 1 - weekday);
  }

  function sundayOfWeek(ymd) {
    return addDays(mondayOfWeek(ymd), 6);
  }

  function easternClock(now) {
    var instant = now instanceof Date ? now : now == null ? new Date() : new Date(now);
    var parts = {};
    new Intl.DateTimeFormat("en-US", {
      timeZone: TIME_ZONE,
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
      weekday: "short",
      hour: "numeric",
      minute: "numeric",
      hourCycle: "h23"
    }).formatToParts(instant).forEach(function (part) {
      parts[part.type] = part.value;
    });
    return {
      ymd: parts.year + "-" + parts.month + "-" + parts.day,
      year: Number(parts.year),
      month: Number(parts.month),
      day: Number(parts.day),
      weekday: WEEKDAY_INDEX[parts.weekday],
      min: (Number(parts.hour) % 24) * 60 + Number(parts.minute)
    };
  }

  function readHoursDate(search) {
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
    var value = params.get("hoursDate");
    if (!value || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return null;
    var stamp = new Date(value + "T12:00:00-05:00");
    if (isNaN(stamp.getTime())) return null;
    if (easternClock(stamp).ymd !== value) {
      stamp = new Date(value + "T12:00:00-04:00");
    }
    if (isNaN(stamp.getTime()) || easternClock(stamp).ymd !== value) return null;
    return stamp;
  }

  function resolveNow(now, search) {
    var override = readHoursDate(search);
    if (override) return override;
    return now instanceof Date ? now : now == null ? new Date() : new Date(now);
  }

  function thanksgivingYmd(year) {
    var nov1 = year + "-11-01";
    var firstThursday = 1 + ((4 - weekdayOf(nov1) + 7) % 7);
    return year + "-11-" + pad2(firstThursday + 21);
  }

  function christmasCloseDates(year) {
    var dates = [year + "-12-24", year + "-12-25"];
    if (year === 2026) dates.push("2026-12-26");
    return dates;
  }

  function holidayClosure(ymd) {
    var year = Number(ymd.slice(0, 4));
    if (ymd === thanksgivingYmd(year)) {
      return { kind: "thanksgiving", reason: "Thanksgiving" };
    }
    if (ymd === year + "-12-24" || ymd === year + "-12-25" || ymd === "2026-12-26") {
      return { kind: "christmas", reason: "Christmas" };
    }
    if (ymd === year + "-01-01") {
      return { kind: "new-year", reason: "New Year's Day" };
    }
    return null;
  }

  function isClosedDate(ymd) {
    return Boolean(holidayClosure(ymd));
  }

  function christmasWindow(year) {
    var start = mondayOfWeek(year + "-12-24");
    var lastClose = christmasCloseDates(year).slice(-1)[0];
    var sunday = sundayOfWeek(lastClose);
    var cap = year + "-12-27";
    var end = sunday < cap ? sunday : cap;
    return { kind: "christmas", start: start, end: end, year: year };
  }

  function thanksgivingWindow(year) {
    var day = thanksgivingYmd(year);
    return { kind: "thanksgiving", start: mondayOfWeek(day), end: sundayOfWeek(day), year: year };
  }

  function newYearWindow(year) {
    return { kind: "new-year", start: year + "-12-28", end: year + 1 + "-01-01", year: year };
  }

  function activeHolidayWindow(now, search) {
    var clock = easternClock(resolveNow(now, search));
    var windows = [
      thanksgivingWindow(clock.year),
      christmasWindow(clock.year),
      newYearWindow(clock.year - 1),
      newYearWindow(clock.year)
    ];
    var i;
    for (i = 0; i < windows.length; i++) {
      if (clock.ymd >= windows[i].start && clock.ymd <= windows[i].end) return windows[i];
    }
    return null;
  }

  function isOpenWeekday(ymd) {
    return weekdayOf(ymd) !== 0 && !holidayClosure(ymd);
  }

  function nextOpenDate(fromYmd) {
    var cursor = addDays(fromYmd, 1);
    var i;
    for (i = 0; i < 14; i++) {
      if (isOpenWeekday(cursor)) return cursor;
      cursor = addDays(cursor, 1);
    }
    return cursor;
  }

  function shortDate(ymd) {
    return MONTHS[Number(ymd.slice(5, 7)) - 1] + " " + Number(ymd.slice(8, 10));
  }

  function weekdayName(ymd) {
    return DAY_NAMES[weekdayOf(ymd)];
  }

  function reopenClause(now, reopenYmd, withDate, search) {
    if (easternClock(resolveNow(now, search)).ymd >= reopenYmd) return "";
    var day = withDate ? weekdayName(reopenYmd) + ", " + shortDate(reopenYmd) : weekdayName(reopenYmd);
    return " Reopening " + day + " at 10 a.m.";
  }

  function holidayNotice(now, search) {
    var instant = resolveNow(now, search);
    var window = activeHolidayWindow(instant, search);
    if (!window) return null;
    if (window.kind === "thanksgiving") {
      var thanksgiving = thanksgivingYmd(window.year);
      return (
        "Holiday hours: Closed " +
        weekdayName(thanksgiving) +
        ", " +
        shortDate(thanksgiving) +
        " for Thanksgiving." +
        reopenClause(instant, nextOpenDate(thanksgiving), false, search)
      );
    }
    if (window.kind === "christmas") {
      var lastClose = christmasCloseDates(window.year).slice(-1)[0];
      var closed =
        window.year === 2026
          ? "Closed Dec 24 through Dec 26 for Christmas."
          : "Closed Dec 24 and Dec 25 for Christmas.";
      return "Holiday hours: " + closed + reopenClause(instant, nextOpenDate(lastClose), true, search);
    }
    var newYear = window.year + 1 + "-01-01";
    return (
      "Holiday hours: Closed " +
      weekdayName(newYear) +
      ", " +
      shortDate(newYear) +
      " for New Year's Day." +
      reopenClause(instant, nextOpenDate(newYear), true, search)
    );
  }

  function closedSpec(ymd) {
    return {
      "@type": "OpeningHoursSpecification",
      validFrom: ymd,
      validThrough: ymd,
      opens: "00:00",
      closes: "00:00"
    };
  }

  function specialOpeningHours(now, search) {
    var year = easternClock(resolveNow(now, search)).year;
    var dates = [];
    var y;
    for (y = year; y <= year + 2; y++) {
      dates.push(thanksgivingYmd(y), y + "-12-24", y + "-12-25", y + "-01-01");
      if (y === 2026) dates.push("2026-12-26");
    }
    var unique = [];
    dates.sort().forEach(function (date) {
      if (unique.indexOf(date) === -1 && date >= year + "-01-01") unique.push(date);
    });
    return unique.map(closedSpec);
  }

  function hoursNodes(doc) {
    var nodes = [];
    doc.querySelectorAll("[data-showroom-hours], .hours").forEach(function (node) {
      if (nodes.indexOf(node) === -1) nodes.push(node);
    });
    doc.querySelectorAll(".site-footer p").forEach(function (node) {
      var text = (node.textContent || "").replace(/\s+/g, " ").trim();
      if (text.indexOf("Monday to Saturday") === 0 && nodes.indexOf(node) === -1) {
        nodes.push(node);
      }
    });
    return nodes;
  }

  function clearNotices(doc) {
    doc.querySelectorAll("[data-holiday-hours-notice]").forEach(function (node) {
      node.remove();
    });
  }

  function paintHours(doc, now, search) {
    if (!doc) return;
    var notice = holidayNotice(now, search);
    clearNotices(doc);
    if (!notice) return;
    hoursNodes(doc).forEach(function (hours) {
      var line = doc.createElement("p");
      line.className = "holiday-hours-notice";
      line.setAttribute("data-holiday-hours-notice", "");
      line.textContent = notice;
      if (hours.parentNode) hours.parentNode.insertBefore(line, hours.nextSibling);
    });
  }

  function visitJson(node, special) {
    if (!node || typeof node !== "object") return false;
    var changed = false;
    if (Array.isArray(node)) {
      node.forEach(function (item) {
        if (visitJson(item, special)) changed = true;
      });
      return changed;
    }
    if (node.openingHoursSpecification) {
      node.specialOpeningHoursSpecification = special;
      changed = true;
    }
    Object.keys(node).forEach(function (key) {
      if (key === "specialOpeningHoursSpecification") return;
      if (visitJson(node[key], special)) changed = true;
    });
    return changed;
  }

  function paintJsonLd(doc, now, search) {
    if (!doc) return;
    var special = specialOpeningHours(now, search);
    doc.querySelectorAll('script[type="application/ld+json"]').forEach(function (script) {
      var data;
      try {
        data = JSON.parse(script.textContent);
      } catch (error) {
        return;
      }
      if (visitJson(data, special)) {
        script.textContent = JSON.stringify(data);
      }
    });
  }

  function paintStoreHours(doc, now, search) {
    paintHours(doc, now, search);
    paintJsonLd(doc, now, search);
  }

  function boot() {
    if (typeof document === "undefined") return;
    function paint() {
      paintStoreHours(document, new Date(), typeof location === "undefined" ? "" : location.search);
    }
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", paint);
    } else {
      paint();
    }
    if (typeof window !== "undefined") {
      window.setInterval(paint, 60000);
    }
  }

  return {
    TIME_ZONE: TIME_ZONE,
    STANDARD_HOURS: STANDARD_HOURS,
    easternClock: easternClock,
    holidayNotice: holidayNotice,
    isClosedDate: isClosedDate,
    specialOpeningHours: specialOpeningHours,
    paintStoreHours: paintStoreHours,
    boot: boot
  };
});
