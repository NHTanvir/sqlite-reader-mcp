# How writes are blocked

1. The file is opened with SQLite's `mode=ro`.
2. An authorizer allows only reading, so `INSERT`, `DROP`, `ATTACH` and most `PRAGMA` statements are refused.
3. Queries are stopped after about 10 seconds, and results are cut at 500 rows.

The server can open any SQLite file that your user account can read. Query results are sent to your AI assistant, so do not point it at data you would not share.
