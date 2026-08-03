"""
Wires together ingestion (chunk -> embed -> store) and the end-to-end
question-answering flow (embed query -> retrieve -> augment -> generate).
"""
from typing import List

import config
from src import db, chunking, embeddings, llm
from src.retrieval import get_top_chunks, RetrievedChunk


def run_ingestion(docs_dir: str = None, db_path: str = None, reset: bool = True) -> int:
    """
    Chunks every document in docs_dir, embeds each chunk, and stores the
    results in SQLite. Returns the number of chunks stored.
    """
    docs_dir = docs_dir or config.DOCS_DIR
    db_path = db_path or config.DB_PATH

    db.init_db(db_path)
    if reset:
        db.clear_db(db_path)

    chunks = chunking.chunk_documents(
        docs_dir, config.CHUNK_SIZE_WORDS, config.CHUNK_OVERLAP_WORDS
    )
    if not chunks:
        return 0

    texts = [c.text for c in chunks]
    vectors = embeddings.embed_batch(texts)

    rows = [
        (c.source, c.index, c.text, vec)
        for c, vec in zip(chunks, vectors)
    ]
    db.insert_chunks_bulk(db_path, rows)
    return len(rows)


def _format_context(chunks: List[RetrievedChunk]) -> str:
    parts = []
    for c in chunks:
        parts.append(f"[Source: {c.source}, chunk {c.chunk_index}]\n{c.content}")
    return "\n\n".join(parts)


def answer_query(question: str, db_path: str = None, top_k: int = None) -> dict:
    """
    Full RAG flow for a single question. Returns a dict with the answer text
    and the retrieved chunks (useful for debugging/citation display).
    """
    db_path = db_path or config.DB_PATH
    top_k = top_k or config.TOP_K

    if db.count_chunks(db_path) == 0:
        return {
            "answer": (
                "The knowledge base is empty. Run `python main.py ingest` first "
                "to build the document index."
            ),
            "chunks": [],
        }

    query_vec = embeddings.embed_text(question)
    top_chunks = get_top_chunks(query_vec, db_path, top_k)
    context = _format_context(top_chunks)

    messages = [
        {"role": "system", "content": config.SYSTEM_PROMPT},
        {
            "role": "user",
            "content": (
                f"Context:\n{context}\n\n"
                f"Question: {question}\n\n"
                "Answer using only the context above."
            ),
        },
    ]
    answer_text = llm.chat_completion(messages)
    return {"answer": answer_text, "chunks": top_chunks}
