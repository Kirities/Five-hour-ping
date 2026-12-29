from datetime import datetime, timezone
from pathlib import Path
import sys
import unittest
from zoneinfo import ZoneInfoNotFoundError

SKILL = Path(__file__).resolve().parents[1] / "skills" / "five-hour-ping"
sys.path.insert(0, str(SKILL / "scripts"))
from preview import build_request

NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)


class PreviewTests(unittest.TestCase):
    def test_overnight(self):
        result = build_request("2026-12-31T21:15", "Asia/Shanghai", now=NOW)
        self.assertEqual(result["preview"], [
            "2026-12-31T21:15+08:00", "2027-01-01T02:15+08:00", "2027-01-01T07:15+08:00"])
        req = result["request"]
        self.assertEqual(req["schedule"].splitlines(), [
            "BEGIN:VEVENT", "DTSTART;TZID=Asia/Shanghai:20261231T211500",
            "RRULE:FREQ=HOURLY;INTERVAL=5", "END:VEVENT"])
        self.assertEqual(req["timing_mode"], "exact_schedule")
        self.assertIn(req["prompt"], (SKILL / "SKILL.md").read_text(encoding="utf-8"))

    def test_single(self):
        result = build_request("2026-01-02T06:00", "Asia/Kathmandu", once=True, now=NOW)
        self.assertEqual(result["preview"], ["2026-01-02T06:00+05:45"])
        self.assertNotIn("RRULE", result["request"]["schedule"])
        self.assertTrue(result["request"]["title"].endswith("Test"))

    def test_past_and_present(self):
        for stamp in ("2025-12-31T23:59", "2026-01-01T00:00"):
            with self.assertRaises(ValueError):
                build_request(stamp, "UTC", now=NOW)

    def test_invalid_zone(self):
        with self.assertRaises(ZoneInfoNotFoundError):
            build_request("2026-01-02T00:00", "Unknown/Nowhere", now=NOW)

    def test_invalid_inputs(self):
        for stamp in ("2026-02-30T11:00", "2026-03-05", "2026-04-22T11:30Z"):
            with self.assertRaises(ValueError):
                build_request(stamp, "UTC", now=NOW)
        with self.assertRaises(ValueError):
            build_request("2026-01-02T00:00", "UTC\nRRULE:FREQ=MINUTELY", now=NOW)

    def test_dst_gap_and_fold(self):
        for stamp in ("2026-03-08T02:30", "2026-11-01T01:30"):
            with self.assertRaises(ValueError):
                build_request(stamp, "America/New_York", now=NOW)

    def test_dst_elapsed(self):
        result = build_request("2026-03-08T00:30", "America/New_York", now=NOW)
        self.assertEqual(result["preview"][1], "2026-03-08T06:30-04:00")
        self.assertIn("warning", result)

    def test_default_activation(self):
        now = datetime(2026, 1, 1, 15, 59, 40, tzinfo=timezone.utc)
        result = build_request(None, "Asia/Singapore", now=now)
        self.assertEqual(result["preview"], [
            "2026-01-02T00:01+08:00",
            "2026-01-02T05:01+08:00",
            "2026-01-02T10:01+08:00",
        ])
        self.assertEqual(result["request"]["title"], "Five Hour Ping")
        self.assertIn("RRULE:FREQ=HOURLY;INTERVAL=5", result["request"]["schedule"])

    def test_default_at_fall_back(self):
        now = datetime(2026, 11, 1, 5, 59, tzinfo=timezone.utc)
        result = build_request(None, "America/New_York", now=now)
        self.assertEqual(result["preview"][0], "2026-11-01T02:00-05:00")

    def test_default_one_off(self):
        result = build_request(None, "UTC", once=True, now=NOW)
        self.assertNotIn("RRULE", result["request"]["schedule"])
        self.assertEqual(len(result["preview"]), 1)

    def test_evening_ping_rolls_over_to_two_am(self):
        result = build_request("2026-01-05T16:00", "Asia/Singapore", now=NOW)
        self.assertEqual(result["preview"], [
            "2026-01-05T16:00+08:00",
            "2026-01-05T21:00+08:00",
            "2026-01-06T02:00+08:00",
        ])
