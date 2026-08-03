import os
import sys
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src import db
from src.retrieval import cosine_similarity, get_top_chunks


def test_cosine_similarity_identical_vectors():
    v = [1.0, 2.0, 3.0]
    assert abs(cosine_similarity(v, v) - 1.0) < 1e-9


def test_cosine_similarity_orthogonal_vectors():
    a = [1.0, 0.0]
    b = [0.0, 1.0]
    assert abs(cosine_similarity(a, b)) < 1e-9


def test_cosine_similarity_zero_vector():
    a = [0.0, 0.0]
    b = [1.0, 2.0]
    assert cosine_similarity(a, b) == 0.0


def test_cosine_similarity_length_mismatch():
    try:
        cosine_similarity([1.0, 2.0], [1.0, 2.0, 3.0])
        raised = False
    except ValueError:
        raised = True
    assert raised, "Expected a ValueError for mismatched vector lengths"


def test_get_top_chunks_ranks_by_similarity():
    with tempfile.TemporaryDirectory() as tmp:
        db_path = os.path.join(tmp, "test.db")
        db.init_db(db_path)

        # Chunk A is identical direction to the query; chunk B is orthogonal.
        db.insert_chunk(db_path, "docA.txt", 0, "relevant chunk", [1.0, 0.0, 0.0])
        db.insert_chunk(db_path, "docB.txt", 0, "irrelevant chunk", [0.0, 1.0, 0.0])
        db.insert_chunk(db_path, "docC.txt", 0, "somewhat relevant", [0.7, 0.7, 0.0])

        query_vec = [1.0, 0.0, 0.0]
        results = get_top_chunks(query_vec, db_path, top_k=2)

        assert len(results) == 2
        assert results[0].source == "docA.txt"
        assert results[0].score > results[1].score
