import unittest

from helper import DatabaseTest
from sqlite_reader_mcp.tools import profile


class ProfileTest(DatabaseTest):
    def test_sample_rows(self):
        result = profile.sample_rows(self.path, "purchase", 2)
        self.assertEqual((len(result["rows"]), result["truncated"]), (2, True))

    def test_column_stats(self):
        self.assertEqual(profile.column_stats(self.path, "purchase", "total"), {
            "rows": 3, "distinct_values": 2, "nulls": 1, "min": 9.5, "max": 20.0})

    def test_unknown_column(self):
        with self.assertRaises(ValueError):
            profile.column_stats(self.path, "purchase", "nope")


if __name__ == "__main__":
    unittest.main()
