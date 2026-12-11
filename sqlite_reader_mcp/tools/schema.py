"""Tools for exploring the structure of a database."""

from ..core import open_db, quote, table_name, tables
from ..protocol import tool

PATH = "Path to the SQLite file"


@tool("List the tables with their row counts.", path=PATH)
def list_tables(path: str):
    with open_db(path) as db:
        return [{"table": name, "rows": db.execute(
            f"SELECT count(*) FROM {quote(name)}").fetchone()[0]}
            for name in tables(db)]


@tool("Describe the columns, foreign keys and indexes of a table.",
      path=PATH, table="Table name")
def describe_table(path: str, table: str):
    with open_db(path) as db:
        name = table_name(db, table)
        columns = db.execute(f"PRAGMA table_info({name})").fetchall()
        keys = db.execute(f"PRAGMA foreign_key_list({name})").fetchall()
        indexes = db.execute(f"PRAGMA index_list({name})").fetchall()
    return {
        "columns": [{"name": c[1], "type": c[2], "not_null": bool(c[3]),
                     "primary_key": bool(c[5])} for c in columns],
        "foreign_keys": [{"column": k[3], "references": k[2], "to": k[4]} for k in keys],
        "indexes": [{"name": i[1], "unique": bool(i[2])} for i in indexes],
    }
