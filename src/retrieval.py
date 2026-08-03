"""
Vector similarity search over chunks stored in SQLite.

For the small document collections used in this project (tens to a few
hundred chunks), brute-force cosine similarity in Python is fast enough and
much easier for beginners to understand than standing up a dedicated
vector database.
"""
import math
from dataclasses import dataclass
from typing import List

from src import db


@dataclass
class RetrievedChunk:
    source: str
    chunk_index: int
    content: str
    score: float


def cosine_similarity(a: List[float], b: List[float]) -> float:
    if len(a) != len(b):
        raise ValueError("Vectors must be the same length to compare")
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def get_top_chunks(query_embedding: List[float], db_path: str, top_k: int) -> List[RetrievedChunk]:
    """Returns the top_k most similar chunks to the given query embedding."""
    rows = db.fetch_all_chunks(db_path)
    scored = [
        RetrievedChunk(
            source=source,
            chunk_index=chunk_index,
            content=content,
            score=cosine_similarity(query_embedding, embedding),
        )
        for (_id, source, chunk_index, content, embedding) in rows
    ]
    scored.sort(key=lambda c: c.score, reverse=True)
    return scored[:top_k]
