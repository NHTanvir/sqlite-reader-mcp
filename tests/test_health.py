import sqlite3
import unittest

from helper import DatabaseTest
from sqlite_reader_mcp.tools import health


class HealthTest(DatabaseTest):
    def test_missing_index(self):
        self.assertEqual(health.find_missing_indexes(self.path),
                         [{"table": "purchase", "column": "customer_id"}])

    def test_index_is_recognized(self):
        db = sqlite3.connect(self.path)
        db.execute("CREATE INDEX by_customer ON purchase (customer_id)")
        db.close()
        self.assertEqual(health.find_missing_indexes(self.path), [])

    def test_integrity(self):
        self.assertTrue(health.check_integrity(self.path)["ok"])


if __name__ == "__main__":
    unittest.main()
