"""
SQLite storage layer for document chunks and their embedding vectors.

Embeddings are stored as JSON-encoded lists of floats in a TEXT column.
This keeps the schema simple and portable (no SQLite extensions needed),
which is appropriate for the small document collections used in this
project (tens to low-hundreds of chunks).
"""
import json
import sqlite3
from contextlib import contextmanager
from typing import Iterable, List, Tuple

SCHEMA = """
CREATE TABLE IF NOT EXISTS chunks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT NOT NULL,
    chunk_index INTEGER NOT NULL,
    content TEXT NOT NULL,
    embedding TEXT NOT NULL
);
"""


@contextmanager
def get_connection(db_path: str):
    conn = sqlite3.connect(db_path)
    try:
        yield conn
    finally:
        conn.close()


def init_db(db_path: str) -> None:
    """Create the chunks table if it doesn't already exist."""
    with get_connection(db_path) as conn:
        conn.execute(SCHEMA)
        conn.commit()


def clear_db(db_path: str) -> None:
    """Remove all existing chunks (used before a fresh ingestion run)."""
    with get_connection(db_path) as conn:
        conn.execute("DELETE FROM chunks")
        conn.commit()


def insert_chunk(db_path: str, source: str, chunk_index: int, content: str, embedding: List[float]) -> None:
    with get_connection(db_path) as conn:
        conn.execute(
            "INSERT INTO chunks (source, chunk_index, content, embedding) VALUES (?, ?, ?, ?)",
            (source, chunk_index, content, json.dumps(embedding)),
        )
        conn.commit()


def insert_chunks_bulk(db_path: str, rows: Iterable[Tuple[str, int, str, List[float]]]) -> None:
    with get_connection(db_path) as conn:
        conn.executemany(
            "INSERT INTO chunks (source, chunk_index, content, embedding) VALUES (?, ?, ?, ?)",
            [(source, idx, content, json.dumps(vec)) for source, idx, content, vec in rows],
        )
        conn.commit()


def fetch_all_chunks(db_path: str) -> List[Tuple[int, str, int, str, List[float]]]:
    """Returns (id, source, chunk_index, content, embedding) for every stored chunk."""
    with get_connection(db_path) as conn:
        cur = conn.execute("SELECT id, source, chunk_index, content, embedding FROM chunks")
        rows = cur.fetchall()
    return [(r[0], r[1], r[2], r[3], json.loads(r[4])) for r in rows]


def count_chunks(db_path: str) -> int:
    with get_connection(db_path) as conn:
        cur = conn.execute("SELECT COUNT(*) FROM chunks")
        return cur.fetchone()[0]
