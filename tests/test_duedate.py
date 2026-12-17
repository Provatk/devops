import unittest
from datetime import date

from service.duedate import due_date


class DueDateTest(unittest.TestCase):
    def test_counts_working_days_only(self):
        # Monday + 5 working days = next Monday
        self.assertEqual(due_date(date(2027, 1, 4), days=5), date(2027, 1, 11))

    def test_weekend_application_starts_on_monday(self):
        self.assertEqual(due_date(date(2027, 1, 9), days=1), date(2027, 1, 11))

    def test_public_holiday_is_skipped(self):
        holiday = frozenset({date(2027, 1, 5)})
        self.assertEqual(due_date(date(2027, 1, 4), holiday, days=1), date(2027, 1, 6))

    def test_standard_period_is_twenty_days(self):
        self.assertEqual(due_date(date(2027, 1, 4)), date(2027, 2, 1))
