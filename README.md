# sqlite-reader-mcp: read-only SQLite access for AI assistants

**sqlite-reader-mcp is an MCP server that lets Claude, Cursor and other AI assistants explore a SQLite database, run SELECT queries and find missing indexes, while every write is refused.**

```bash
pip install git+https://github.com/NHTanvir/sqlite-reader-mcp
claude mcp add sqlite-reader -- sqlite-reader-mcp
```

Then ask: *"What tables are in ./shop.db, and which customers spent the most?"*

No dependencies, no API key, Python 3.10 or later. Works with Claude Code, Claude Desktop, Cursor and any other MCP client that runs stdio servers.

## Tools

| Tool | What it does |
|---|---|
| `list_tables` | List the tables with their row counts. |
| `describe_table` | Describe the columns, foreign keys and indexes of a table. |
| `run_query` | Run a SELECT statement; anything that writes is refused. |
| `explain_query` | Show how SQLite would run a query, including the indexes it uses. |
| `sample_rows` | Show a few rows of a table. |
| `column_stats` | Count the values, distinct values and nulls in a column, with its range. |
| `find_missing_indexes` | Find foreign key columns without an index, which slow down joins. |
| `check_integrity` | Check the database file for corruption. |

## Other MCP clients

```json
{ "mcpServers": { "sqlite-reader": { "command": "sqlite-reader-mcp" } } }
```

## FAQ

### Does it change anything?

No. Databases are opened read-only and an authorizer refuses every write. See [how writes are blocked](docs/safety.md).

### What are its limits?

Queries stop after about 10 seconds and return at most 500 rows. Binary values are shown as their size.

## Develop

```bash
python -m unittest discover -s tests
```

MIT licensed. Early release (0.1.0): bug reports are welcome.
