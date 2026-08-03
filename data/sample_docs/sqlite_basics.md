# SQLite for Local Data Storage

SQLite is a serverless, self-contained SQL database engine. An entire SQLite database lives in a single file on disk, with no separate database server process to install, configure, or run. It is the most widely deployed database engine in the world, used inside web browsers, mobile phones, and countless applications.

## Why SQLite fits this project

For a local RAG assistant, SQLite is an excellent fit because:

- It requires no setup — Python's built-in `sqlite3` module can create and query a database with no extra installation.
- It is cross-platform, working identically on Windows, macOS, and Linux.
- A single `.db` file can store both the text of each document chunk and its embedding vector (serialized as JSON), which is exactly what our retrieval pipeline needs.

## Basic SQLite operations

Creating a table:

```sql
CREATE TABLE chunks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT,
    content TEXT,
    embedding TEXT
);
```

Inserting a row:

```sql
INSERT INTO chunks (source, content, embedding) VALUES ('doc1.txt', 'some text', '[0.1, 0.2, 0.3]');
```

Querying rows:

```sql
SELECT * FROM chunks WHERE source = 'doc1.txt';
```

These three operations — create, insert, select — are all students need to understand to follow the database layer used in this project's `src/db.py` module.
