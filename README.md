# Ela-G-zey-Microsoft-Internship-Foundry-Local-Project
Local RAG AI Assistant with Microsoft Foundry Local Project

A fully offline document Q&A chatbot built with **Microsoft Foundry Local**, **SQLite**, and the **Retrieval-Augmented Generation (RAG)** pattern.

This repository implements the one-month *Local RAG AI Assistant with Foundry Local* summer school plan. It contains a complete, working reference implementation students can study, run, extend, and use as a template for their own team projects.


## What this does

1. **Ingests** a small folder of local documents (`data/sample_docs/`), splits them into chunks.
2. **Embeds** each chunk with a Foundry Local embedding model and stores the chunk + vector in a local **SQLite** database.
3. At query time, **embeds the user's question**, computes cosine similarity against stored chunks, and retrieves the top-K most relevant chunks.
4. **Augments** a prompt with those chunks and sends it to a local chat model running through Foundry Local.
5. Returns a **grounded answer** — with an instruction to the model to say "I don't know" if the context doesn't contain the answer.

Everything runs **100% on-device**. No cloud API keys, no internet connection required at inference time.

---

## Architecture

```
┌─────────────┐      ┌────────────────────┐      ┌─────────────────────┐
│   User CLI   │ ───► │  Retrieval Pipeline │ ───► │  SQLite Vector Store │
│ (or Streamlit)│      │  (src/retrieval.py) │◄──── │  (src/db.py)          │
└─────────────┘      └─────────┬──────────┘      └─────────────────────┘
                                │ augmented prompt
                                ▼
                     ┌────────────────────┐
                     │  Foundry Local LLM  │
                     │  (src/llm.py)       │
                     └────────────────────┘
```

- **Client layer**: `app_cli.py` (console) or `app_streamlit.py` (optional web UI)
- **Pipeline layer**: `src/retrieval.py`, `src/pipeline.py`
- **Data layer**: `src/db.py` + `rag.db` (SQLite file, created on first run)
- **AI layer**: `src/llm.py` (Foundry Local SDK — embeddings + chat completion)

---

## Requirements

- Python 3.10+
- Windows, macOS, or Linux
- [Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started) installed (CLI + SDK)
- No GPU required — CPU/NPU acceleration is handled automatically by Foundry Local

Install Foundry Local (once per machine) — follow the official guide:
https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started

Then install Python dependencies:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

---

## Quick start

```bash
# 1. Ingest the sample documents (chunk + embed + store in SQLite)
python main.py ingest

# 2. Ask a question from the console
python main.py ask "What is Foundry Local?"

# 3. Or launch the interactive chat loop
python main.py chat

# 4. (Optional) Launch the Streamlit web UI
streamlit run app_streamlit.py
```

Add your own documents by dropping `.txt` or `.md` files into `data/sample_docs/` and re-running `python main.py ingest`.

---

## Project layout

```
local-rag-assistant/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── main.py                  # CLI entry point (ingest / ask / chat)
├── app_streamlit.py          # Optional web UI (stretch goal, Option B)
├── config.py                  # Central configuration (model names, chunk size, etc.)
├── src/
│   ├── __init__.py
│   ├── db.py                  # SQLite schema + CRUD helpers
│   ├── chunking.py             # Document loading + chunk splitting
│   ├── embeddings.py            # Foundry Local embedding wrapper
│   ├── llm.py                    # Foundry Local chat completion wrapper
│   ├── retrieval.py               # Cosine similarity + top-K search
│   └── pipeline.py                 # Wires ingestion + Q&A together
├── data/
│   └── sample_docs/                 # Starter knowledge base (edit/replace freely)
│       ├── foundry_local.md
│       ├── rag_overview.md
│       └── sqlite_basics.md
├── tests/
│   ├── test_chunking.py
│   ├── test_db.py
│   └── test_retrieval.py
└── docs/
    ├── PROJECT_PLAN.md          # The original 6-week program plan
    ├── ARCHITECTURE.md
    └── STUDENT_CHECKLIST.md
```

---

## Program Plan

The full 6-week phased curriculum (Foundational Learning → Project Implementation → Testing & Documentation) that this repository supports is in [`docs/PROJECT_PLAN.md`](docs/PROJECT_PLAN.md).

Weekly milestones map to this repo as follows:

| Week | Milestone | Where in repo |
|---|---|---|
| 1 | Foundry Local installed, "Hello Model" test, skeleton project | `main.py`, `src/llm.py` |
| 2 | Embeddings + cosine similarity demo, SQLite schema design | `src/embeddings.py`, `src/db.py` |
| 3 | Ingestion pipeline + `get_top_chunks()` retrieval | `src/chunking.py`, `src/retrieval.py` |
| 4 | LLM integration + working end-to-end Q&A + UI | `src/pipeline.py`, `main.py`, `app_streamlit.py` |
| 5 | Test cases, evaluation, debugging | `tests/`, `docs/STUDENT_CHECKLIST.md` |
| 6 | Documentation + final presentation | `README.md`, `docs/` |

---

## Testing

```bash
pip install pytest
pytest tests/ -v
```

Tests cover chunking logic, the SQLite layer, and cosine-similarity retrieval — all without requiring Foundry Local to be installed (LLM/embedding calls are mocked), so students can validate their logic before the runtime is even set up.

---

## Configuration

All tunables live in `config.py`:

| Setting | Default | Purpose |
|---|---|---|
| `EMBEDDING_MODEL` | `qwen3-0.6b-embedding` | Model used to embed chunks/queries |
| `CHAT_MODEL` | `phi-3.5-mini` | Model used to generate answers |
| `CHUNK_SIZE_WORDS` | `180` | Approx. words per chunk |
| `CHUNK_OVERLAP_WORDS` | `30` | Overlap between consecutive chunks |
| `TOP_K` | `3` | Number of chunks retrieved per query |
| `DB_PATH` | `rag.db` | SQLite file location |

`phi-3.5-mini` and `qwen3-0.6b-embedding` are Foundry Local's most widely used, well-documented chat and embedding aliases as of mid-2026 — both are small, fast, and run comfortably on CPU, which is why they're the defaults here. The catalog does change over time, though, so run `foundry model list` on your machine and update `config.py` if either alias is no longer available.

---

## Troubleshooting

- **`foundry` command not found** → Foundry Local isn't installed or isn't on PATH. Re-run the official installer for your OS.
- **Model download is slow the first time** → Foundry Local downloads models on first use and caches them locally; subsequent runs are fast.
- **Empty/irrelevant answers** → Check `python main.py ingest` actually populated `rag.db` (see `src/db.py:count_chunks()`), and confirm your `TOP_K` and chunk size are reasonable for your documents.
- **Slow responses** → Try a smaller chat model, reduce `TOP_K`, or reduce `CHUNK_SIZE_WORDS`.

---

## License

MIT — see [`LICENSE`](LICENSE). Free to use and adapt for classroom purposes.
