import os
import sys
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.chunking import split_into_chunks, load_documents, chunk_documents


def test_split_into_chunks_basic():
    text = " ".join(f"word{i}" for i in range(100))
    chunks = split_into_chunks(text, chunk_size_words=20, overlap_words=5)
    assert len(chunks) > 1
    # Each chunk (except possibly the last) should have exactly 20 words
    for c in chunks[:-1]:
        assert len(c.split()) == 20


def test_split_into_chunks_short_text():
    text = "just a few words here"
    chunks = split_into_chunks(text, chunk_size_words=180, overlap_words=30)
    assert len(chunks) == 1
    assert chunks[0] == text


def test_split_into_chunks_empty_text():
    assert split_into_chunks("", chunk_size_words=180, overlap_words=30) == []


def test_split_into_chunks_invalid_overlap():
    try:
        split_into_chunks("some words here", chunk_size_words=10, overlap_words=10)
        raised = False
    except ValueError:
        raised = True
    assert raised, "Expected a ValueError when overlap_words >= chunk_size_words"


def test_load_documents_and_chunk_documents():
    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "a.txt"), "w") as f:
            f.write("hello world " * 50)
        with open(os.path.join(tmp, "b.md"), "w") as f:
            f.write("another document " * 50)
        with open(os.path.join(tmp, "ignore.png"), "w") as f:
            f.write("not a real image, should be ignored")

        docs = load_documents(tmp)
        assert len(docs) == 2  # png ignored

        chunks = chunk_documents(tmp, chunk_size_words=20, overlap_words=5)
        sources = {c.source for c in chunks}
        assert sources == {"a.txt", "b.md"}
        assert len(chunks) > 2
