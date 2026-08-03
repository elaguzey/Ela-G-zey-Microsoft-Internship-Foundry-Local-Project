import os
import sys
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src import db


def test_init_and_count_empty():
    with tempfile.TemporaryDirectory() as tmp:
        db_path = os.path.join(tmp, "test.db")
        db.init_db(db_path)
        assert db.count_chunks(db_path) == 0


def test_insert_and_fetch_chunk():
    with tempfile.TemporaryDirectory() as tmp:
        db_path = os.path.join(tmp, "test.db")
        db.init_db(db_path)
        db.insert_chunk(db_path, "doc1.txt", 0, "hello world", [0.1, 0.2, 0.3])

        rows = db.fetch_all_chunks(db_path)
        assert len(rows) == 1
        _id, source, chunk_index, content, embedding = rows[0]
        assert source == "doc1.txt"
        assert chunk_index == 0
        assert content == "hello world"
        assert embedding == [0.1, 0.2, 0.3]


def test_insert_chunks_bulk_and_clear():
    with tempfile.TemporaryDirectory() as tmp:
        db_path = os.path.join(tmp, "test.db")
        db.init_db(db_path)

        rows = [
            ("doc1.txt", 0, "first chunk", [0.1, 0.2]),
            ("doc1.txt", 1, "second chunk", [0.3, 0.4]),
            ("doc2.txt", 0, "another doc", [0.5, 0.6]),
        ]
        db.insert_chunks_bulk(db_path, rows)
        assert db.count_chunks(db_path) == 3

        db.clear_db(db_path)
        assert db.count_chunks(db_path) == 0
