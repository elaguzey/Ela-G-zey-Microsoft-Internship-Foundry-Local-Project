"""
Central configuration for the Local RAG Assistant.

Values can be overridden via environment variables (see .env.example).
Run `foundry model list` on your machine to see which model aliases are
actually installed, and update CHAT_MODEL / EMBEDDING_MODEL accordingly.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# --- Foundry Local model aliases ---
# phi-3.5-mini is Microsoft's most widely used small chat model for on-device
# scenarios like this project (fast, good quality, runs well on CPU).
CHAT_MODEL = os.getenv("CHAT_MODEL", "phi-3.5-mini")

# qwen3-0.6b-embedding is Foundry Local's current dedicated embedding model,
# purpose-built for semantic search / RAG (as opposed to a chat model).
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "qwen3-0.6b-embedding")

# --- Chunking ---
CHUNK_SIZE_WORDS = int(os.getenv("CHUNK_SIZE_WORDS", "180"))
CHUNK_OVERLAP_WORDS = int(os.getenv("CHUNK_OVERLAP_WORDS", "30"))

# --- Retrieval ---
TOP_K = int(os.getenv("TOP_K", "3"))

# --- Storage ---
DB_PATH = os.getenv("DB_PATH", "rag.db")
DOCS_DIR = os.getenv("DOCS_DIR", "data/sample_docs")

# --- Prompting ---
SYSTEM_PROMPT = (
    "You are a helpful assistant that answers questions ONLY using the "
    "provided context. If the answer is not contained in the context, "
    "say 'I don't have enough information to answer that.' Do not make "
    "up information. When possible, mention which source document your "
    "answer came from."
)
