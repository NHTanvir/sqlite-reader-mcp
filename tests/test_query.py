import sqlite3
import unittest

from helper import DatabaseTest
from sqlite_reader_mcp.tools import query


class QueryTest(DatabaseTest):
    def test_select(self):
        result = query.run_query(self.path, "SELECT name FROM customer ORDER BY id", 1)
        self.assertEqual(result, {"columns": ["name"], "rows": [["Ann"]],
                                  "truncated": True})

    def test_writes_are_refused(self):
        for sql in ("DELETE FROM customer", "DROP TABLE customer",
                    "INSERT INTO customer VALUES (3, 'Eve')",
                    "ATTACH DATABASE ':memory:' AS other",
                    "PRAGMA writable_schema = 1", "VACUUM"):
            with self.subTest(sql), self.assertRaises(sqlite3.Error):
                query.run_query(self.path, sql)
        rows = query.run_query(self.path, "SELECT count(*) FROM customer")["rows"]
        self.assertEqual(rows, [[2]])

    def test_explain(self):
        plan = query.explain_query(self.path, "SELECT * FROM customer WHERE id = 1")
        self.assertIn("PRIMARY KEY", plan[0])


if __name__ == "__main__":
    unittest.main()
