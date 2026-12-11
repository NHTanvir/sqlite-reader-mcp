"""Tools for running read-only SQL."""

from ..core import fetch, open_db
from ..protocol import tool

PATH = "Path to the SQLite file"
SQL = "One SELECT statement"


@tool("Run a SELECT statement; anything that writes is refused.",
      path=PATH, sql=SQL, limit="Maximum rows to return, up to 500")
def run_query(path: str, sql: str, limit: int = 100):
    with open_db(path) as db:
        return fetch(db.execute(sql), limit)


@tool("Show how SQLite would run a query, including the indexes it uses.",
      path=PATH, sql=SQL)
def explain_query(path: str, sql: str):
    with open_db(path) as db:
        return [row[3] for row in db.execute("EXPLAIN QUERY PLAN " + sql)]
