"""Open SQLite databases so that nothing can be changed."""

import sqlite3
import time
from contextlib import contextmanager
from pathlib import Path

PRAGMAS = {"table_info", "foreign_key_list", "index_list", "index_info", "quick_check"}
ALLOWED = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_RECURSIVE}
TIME_LIMIT = 10


def authorize(action, first, second, *_):
    """Allow reading only, so ATTACH and every write is refused."""
    if action in ALLOWED:
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_FUNCTION and second != "load_extension":
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_PRAGMA and first.lower() in PRAGMAS:
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


@contextmanager
def open_db(path):
    file = Path(path).expanduser().resolve()
    if not file.is_file():
        raise ValueError(f"Database not found: {path}")
    db = sqlite3.connect(file.as_uri() + "?mode=ro", uri=True)
    deadline = time.monotonic() + TIME_LIMIT
    db.set_authorizer(authorize)
    db.set_progress_handler(lambda: time.monotonic() > deadline, 10000)
    try:
        yield db
    finally:
        db.close()


def tables(db):
    rows = db.execute("SELECT name FROM sqlite_master WHERE type = 'table' "
                      "AND name NOT LIKE 'sqlite~_%' ESCAPE '~' ORDER BY name")
    return [name for name, in rows]


def quote(name):
    return '"' + name.replace('"', '""') + '"'


def table_name(db, name):
    """Return the quoted name of a table or view that exists."""
    row = db.execute("SELECT name FROM sqlite_master WHERE type IN ('table', 'view') "
                     "AND name = ?", (name,)).fetchone()
    if row is None:
        raise ValueError(f"No such table: {name}")
    return quote(row[0])


def fetch(cursor, limit):
    """Return rows as JSON-friendly values."""
    limit = max(1, min(limit, 500))
    rows = cursor.fetchmany(limit + 1)
    clean = [[f"<{len(value)} bytes>" if isinstance(value, bytes) else value
              for value in row] for row in rows[:limit]]
    columns = [column[0] for column in cursor.description or ()]
    return {"columns": columns, "rows": clean, "truncated": len(rows) > limit}
