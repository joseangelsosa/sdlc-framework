from datetime import datetime, timezone
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import usage_notice


class UsageNoticeTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 30, 14, tzinfo=timezone.utc)

    def test_future_reset_in_local_zone_even_without_percentage(self):
        reset = datetime(2026, 12, 30, 17, 4, tzinfo=timezone.utc).timestamp()
        notice = usage_notice.format_notice(None, 19, reset, "Europe/Madrid", self.now)
        self.assertEqual(notice, "5 h: no disponible, reinicio a las 18:04 (Madrid). Semanal: 81 %.")

    def test_next_local_day_includes_date(self):
        reset = datetime(2026, 12, 30, 23, 30, tzinfo=timezone.utc).timestamp()
        self.assertEqual(usage_notice.reset_label(reset, "Europe/Madrid", self.now),
                         "31/12/2026 00:30 (Madrid)")

    def test_invalid_or_past_reset_is_omitted(self):
        for reset, zone in [(None, "Europe/Madrid"), (float("nan"), "Europe/Madrid"),
                            (float("inf"), "Europe/Madrid"), (0, "Europe/Madrid"),
                            (1e300, "Europe/Madrid"), (9999999999, "Invalid/Zone"),
                            (9999999999, None)]:
            with self.subTest(reset=reset, zone=zone):
                notice = usage_notice.format_notice(66, 18, reset, zone, self.now)
                self.assertEqual(notice, "5 h: 34 %. Semanal: 82 %.")

    def test_percentages_are_bounded_and_invalid_values_are_unavailable(self):
        self.assertEqual(usage_notice.remaining(-5), "100 %")
        self.assertEqual(usage_notice.remaining(105), "0 %")
        for value in (None, float("nan"), True, "20"):
            self.assertEqual(usage_notice.remaining(value), "no disponible")
