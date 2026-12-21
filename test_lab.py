import unittest
from unittest.mock import patch

import lab


class LabTests(unittest.TestCase):
    def test_subnet(self):
        self.assertIn("192.0.2.1 to 192.0.2.30  (30)", lab.subnet("192.0.2.30/27"))

    def test_point_to_point(self):
        self.assertIn("192.0.2.0 to 192.0.2.1  (2)", lab.subnet("192.0.2.1/31"))

    def test_single(self):
        self.assertIn("(1)", lab.subnet("192.0.2.1/32"))

    def test_missing_prefix(self):
        with self.assertRaises(ValueError):
            lab.subnet("192.0.2.1")

    def test_expiry(self):
        self.assertIn("14s late", lab.timing(2, 134, 120))
        self.assertIn("expired on arrival", lab.timing(2, 120, 120))
        self.assertIn("1s left", lab.timing(2, 119, 120))

    def test_bad_clock(self):
        with self.assertRaises(ValueError):
            lab.timing(5, 3, 120)

    @patch("lab.sample", return_value=[0, 3, 5, 6, 9])
    @patch("builtins.input", side_effect=["0", "3", "5", "6", "8"])
    @patch("builtins.print")
    def test_quiz(self, output, answer, draw):
        lab.quiz()
        output.assert_called_with("Score  4/5")
