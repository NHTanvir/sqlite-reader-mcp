import sqlite3
import tempfile
import unittest
from pathlib import Path


class DatabaseTest(unittest.TestCase):
    """Gives each test a small shop database."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = str(Path(temp.name) / "shop.db")
        db = sqlite3.connect(self.path)
        db.executescript("""
            CREATE TABLE customer (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
            CREATE TABLE purchase (
                id INTEGER PRIMARY KEY,
                customer_id INTEGER REFERENCES customer (id),
                total REAL
            );
            INSERT INTO customer VALUES (1, 'Ann'), (2, 'Bob');
            INSERT INTO purchase VALUES (1, 1, 9.5), (2, 1, 20), (3, 2, NULL);
        """)
        db.close()
