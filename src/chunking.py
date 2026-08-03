"""
Document loading and chunk-splitting.

Documents are split into overlapping word-count windows. This is a simple
and robust strategy for beginner students to reason about (vs. sentence- or
token-aware splitting), and works well for the short knowledge-base
documents (course notes, FAQs, manuals) targeted by this project.
"""
import os
from dataclasses import dataclass
from typing import List


@dataclass
class Chunk:
    source: str
    index: int
    text: str


def load_documents(docs_dir: str) -> List[tuple]:
    """Returns a list of (filename, raw_text) for every .txt/.md file in docs_dir."""
    documents = []
    if not os.path.isdir(docs_dir):
        raise FileNotFoundError(f"Documents directory not found: {docs_dir}")

    for filename in sorted(os.listdir(docs_dir)):
        if filename.lower().endswith((".txt", ".md")):
            path = os.path.join(docs_dir, filename)
            with open(path, "r", encoding="utf-8") as f:
                documents.append((filename, f.read()))

    if not documents:
        raise FileNotFoundError(
            f"No .txt or .md files found in {docs_dir}. Add some documents first."
        )
    return documents


def split_into_chunks(text: str, chunk_size_words: int, overlap_words: int) -> List[str]:
    """Splits text into overlapping chunks of approximately chunk_size_words words."""
    words = text.split()
    if not words:
        return []

    if overlap_words >= chunk_size_words:
        raise ValueError("overlap_words must be smaller than chunk_size_words")

    chunks = []
    start = 0
    step = chunk_size_words - overlap_words
    while start < len(words):
        window = words[start:start + chunk_size_words]
        chunks.append(" ".join(window))
        if start + chunk_size_words >= len(words):
            break
        start += step
    return chunks


def chunk_documents(docs_dir: str, chunk_size_words: int, overlap_words: int) -> List[Chunk]:
    """Loads every document in docs_dir and splits each into Chunk objects."""
    all_chunks: List[Chunk] = []
    for filename, text in load_documents(docs_dir):
        pieces = split_into_chunks(text, chunk_size_words, overlap_words)
        for i, piece in enumerate(pieces):
            all_chunks.append(Chunk(source=filename, index=i, text=piece))
    return all_chunks
