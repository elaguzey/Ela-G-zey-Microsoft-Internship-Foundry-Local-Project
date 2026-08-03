"""
Thin wrapper around Foundry Local's chat completion model.
"""
from functools import lru_cache
from typing import List, Dict

import config

try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
except ImportError:  # pragma: no cover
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
def _get_chat_client(alias: str):
    """Downloads (if needed), loads, and returns a chat client for `alias`."""
    manager = _ensure_manager()
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    return model.get_chat_client()


def chat_completion(messages: List[Dict[str, str]], temperature: float = 0.2) -> str:
    """Sends a chat-style message list to the local model and returns the text reply."""
    client = _get_chat_client(config.CHAT_MODEL)
    client.settings.temperature = temperature
    response = client.complete_chat(messages)
    return response.choices[0].message.content


def hello_model_test() -> str:
    """Week-1 'Hello Model' smoke test used to confirm Foundry Local is working."""
    return chat_completion(
        [
            {"role": "system", "content": "You are a friendly test assistant."},
            {"role": "user", "content": "Hello, world! Please complete this greeting."},
        ]
    )
