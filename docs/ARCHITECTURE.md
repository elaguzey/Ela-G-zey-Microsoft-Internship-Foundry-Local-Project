# Architecture

## Overview

The Local RAG Assistant has four layers, all running on a single machine:

1. **Client layer** — how the user asks questions.
   - `main.py` (CLI: `ingest`, `ask`, `chat`, `hello`)
   - `app_streamlit.py` (optional web chat UI)
2. **Pipeline layer** — orchestrates retrieval and generation.
   - `src/pipeline.py` — `run_ingestion()` and `answer_query()`
3. **Data layer** — persists document chunks and their embeddings.
   - `src/db.py` (SQLite) + `src/chunking.py` (document loading/splitting)
   - `rag.db` (created on first ingestion run)
4. **AI layer** — on-device model inference via Foundry Local.
   - `src/embeddings.py` (embedding model)
   - `src/llm.py` (chat model)

## Data flow: ingestion

```
data/sample_docs/*.md,*.txt
        │
        ▼
src/chunking.py  (split into overlapping word-count chunks)
        │
        ▼
src/embeddings.py  (Foundry Local embedding model → vector per chunk)
        │
        ▼
src/db.py  (INSERT into SQLite: source, chunk_index, content, embedding JSON)
```

## Data flow: answering a question

```
User question
        │
        ▼
src/embeddings.py  (embed the question)
        │
        ▼
src/retrieval.py   (cosine similarity vs. every stored chunk → top-K)
        │
        ▼
src/pipeline.py    (build augmented prompt: system prompt + context + question)
        │
        ▼
src/llm.py         (Foundry Local chat model → grounded answer)
        │
        ▼
Answer + cited source chunks returned to the client layer
```

## Design decisions

- **Brute-force similarity search** was chosen over a dedicated vector database because student knowledge bases are small (tens to a few hundred chunks). This keeps the codebase approachable — no new database technology beyond SQLite is required.
- **Word-count chunking** (not sentence- or token-aware) keeps the splitting logic in `src/chunking.py` easy to read and reason about for beginners, while still producing reasonably coherent passages for the short documents used in this program.
- **Embeddings stored as JSON in a TEXT column** avoids any SQLite extension dependency, keeping setup to "just Python's built-in `sqlite3` module."
- **System prompt instructs the model to say "I don't know"** when context is insufficient — a core responsible-AI practice emphasized throughout Phase 2 and tested explicitly in Phase 3.
