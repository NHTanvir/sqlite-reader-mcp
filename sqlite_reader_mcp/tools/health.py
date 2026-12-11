"""Tools that look for problems in a database."""

from ..core import open_db, quote, tables
from ..protocol import tool

PATH = "Path to the SQLite file"


@tool("Find foreign key columns without an index, which slow down joins.", path=PATH)
def find_missing_indexes(path: str):
    missing = []
    with open_db(path) as db:
        for table in tables(db):
            name = quote(table)
            indexed = {row[1] for row in db.execute(f"PRAGMA table_info({name})")
                       if row[5] == 1}
            for index in db.execute(f"PRAGMA index_list({name})").fetchall():
                first = db.execute(f"PRAGMA index_info({quote(index[1])})").fetchone()
                indexed.add(first[2])
            for key in db.execute(f"PRAGMA foreign_key_list({name})").fetchall():
                if key[1] == 0 and key[3] not in indexed:
                    missing.append({"table": table, "column": key[3]})
    return missing


@tool("Check the database file for corruption.", path=PATH)
def check_integrity(path: str):
    with open_db(path) as db:
        messages = [row[0] for row in db.execute("PRAGMA quick_check")]
    return {"ok": messages == ["ok"], "messages": messages}
