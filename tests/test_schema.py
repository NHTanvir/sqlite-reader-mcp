import unittest

from helper import DatabaseTest
from sqlite_reader_mcp.tools import schema


class SchemaTest(DatabaseTest):
    def test_list_tables(self):
        self.assertEqual(schema.list_tables(self.path), [
            {"table": "customer", "rows": 2}, {"table": "purchase", "rows": 3}])

    def test_describe_table(self):
        result = schema.describe_table(self.path, "purchase")
        self.assertEqual(result["foreign_keys"][0]["references"], "customer")
        self.assertTrue(result["columns"][0]["primary_key"])

    def test_unknown_table(self):
        with self.assertRaises(ValueError):
            schema.describe_table(self.path, "nope")

    def test_missing_file_is_not_created(self):
        with self.assertRaises(ValueError):
            schema.list_tables(self.path + ".none")


if __name__ == "__main__":
    unittest.main()
