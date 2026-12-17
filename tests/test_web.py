import unittest

from service.web import respond


class WebTest(unittest.TestCase):
    def test_health(self):
        self.assertEqual(respond("/health")[0], 200)

    def test_health_shows_version(self):
        self.assertIn("version", respond("/health")[1])

    def test_due_date(self):
        status, body = respond("/due-date?received=2027-01-04")
        self.assertEqual((status, body["decision_due"]), (200, "2027-02-01"))

    def test_bad_date_is_rejected(self):
        self.assertEqual(respond("/due-date?received=tomorrow")[0], 400)
