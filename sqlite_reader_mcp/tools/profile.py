"""Tools for getting to know the data in a table."""

from ..core import fetch, open_db, quote, table_name
from ..protocol import tool

PATH = "Path to the SQLite file"
TABLE = "Table name"


@tool("Show a few rows of a table.", path=PATH, table=TABLE,
      limit="Maximum rows to return")
def sample_rows(path: str, table: str, limit: int = 5):
    with open_db(path) as db:
        return fetch(db.execute(f"SELECT * FROM {table_name(db, table)}"), limit)


@tool("Count the values, distinct values and nulls in a column, with its range.",
      path=PATH, table=TABLE, column="Column name")
def column_stats(path: str, table: str, column: str):
    with open_db(path) as db:
        name = table_name(db, table)
        known = [row[1] for row in db.execute(f"PRAGMA table_info({name})")]
        if column not in known:
            raise ValueError(f"No such column: {column}")
        col = quote(column)
        result = fetch(db.execute(
            f"SELECT count(*) AS rows, count(DISTINCT {col}) AS distinct_values, "
            f"count(*) - count({col}) AS nulls, min({col}) AS min, max({col}) AS max "
            f"FROM {name}"), 1)
    return dict(zip(result["columns"], result["rows"][0]))
