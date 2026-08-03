"""
Thin wrapper around Foundry Local's embedding model.

Foundry Local's Python SDK (package: foundry-local-sdk, module: foundry_local_sdk)
manages downloading, caching, and loading models, and exposes a native
embedding client per loaded model. This module isolates that integration so
the rest of the codebase (and the tests) don't need Foundry Local installed
to be exercised.
"""
from functools import lru_cache
from typing import List

import config

try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
except ImportError:  # pragma: no cover - only hit if SDK isn't installed
    Configuration = None
    FoundryLocalManager = None


def _ensure_manager():
    if FoundryLocalManager is None:
        raise RuntimeError(
            "foundry-local-sdk is not installed. Run: pip install foundry-local-sdk"
        )
    if FoundryLocalManager.instance is None:
        FoundryLocalManager.initialize(Configuration(app_name="local-rag-assistant"))
    return FoundryLocalManager.instance


@lru_cache(maxsize=1)
def _get_embedding_client(alias: str):
    """Downloads (if needed), loads, and returns an embedding client for `alias`."""
    manager = _ensure_manager()
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    return model.get_embedding_client()


def embed_text(text: str) -> List[float]:
    """Returns the embedding vector for a single piece of text."""
    client = _get_embedding_client(config.EMBEDDING_MODEL)
    response = client.generate_embedding(text)
    return response.data[0].embedding


def embed_batch(texts: List[str]) -> List[List[float]]:
    """Returns embedding vectors for a list of texts in one call where possible."""
    client = _get_embedding_client(config.EMBEDDING_MODEL)
    response = client.generate_embeddings(texts)
    return [item.embedding for item in response.data]
