"""Reusable LangChain chat model configured for Elice's OpenAI-compatible API."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

DEFAULT_ELICE_MODEL = "openai/gpt-5-mini"


def _env_value(*names: str) -> str | None:
    """Return the first configured environment variable value."""
    for name in names:
        value = os.getenv(name, "").strip()
        if value and value != name:
            return value
    return None


def get_elice_model(
    model: str | None = None,
    *,
    timeout: int = 300,
    max_tokens: int | None = 25_000,
    **kwargs: Any,
) -> ChatOpenAI:
    """Create a LangChain chat model that talks to Elice.

    Expected `.env` values:
    - `ELICE_API_KEY` or `OPENAI_API_KEY`
    - `ELICE_API_BASE_URL` or `OPENAI_API_BASE_URL`
    - optional `ELICE_CHAT_MODEL` or `OPENAI_CHAT_MODEL`
    """
    load_dotenv(Path(__file__).resolve().parent / ".env")

    api_key = _env_value("ELICE_API_KEY", "OPENAI_API_KEY")
    base_url = _env_value("ELICE_API_BASE_URL", "OPENAI_API_BASE_URL", "OPENAI_BASE_URL")
    model_name = model or _env_value("ELICE_CHAT_MODEL", "OPENAI_CHAT_MODEL") or DEFAULT_ELICE_MODEL

    if not api_key:
        raise ValueError("Missing ELICE_API_KEY or OPENAI_API_KEY in environment.")
    if not base_url:
        raise ValueError("Missing ELICE_API_BASE_URL or OPENAI_API_BASE_URL in environment.")

    model_kwargs: dict[str, Any] = {
        "model": model_name,
        "api_key": api_key,
        "base_url": base_url,
        "timeout": timeout,
        **kwargs,
    }
    if max_tokens is not None:
        model_kwargs["max_tokens"] = max_tokens

    return ChatOpenAI(**model_kwargs)


create_elice_model = get_elice_model
