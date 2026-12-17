"""Configuration helpers for an OpenAI-compatible LLM client.

The module intentionally avoids third-party dependencies so the Day 2
learning project can run in a clean Python environment.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping


DEFAULT_BASE_URL = "https://api.openai.com/v1"
DEFAULT_MODEL = "gpt-4.1-mini"


@dataclass(frozen=True)
class LLMConfig:
    api_key: str
    model: str = DEFAULT_MODEL
    base_url: str = DEFAULT_BASE_URL
    timeout_seconds: float = 30.0
    max_retries: int = 2
    retry_backoff_seconds: float = 0.8
    temperature: float = 0.2
    max_tokens: int | None = None
    log_dir: Path = Path("logs")
    json_response_format: str = "auto"

    @property
    def chat_completions_url(self) -> str:
        return f"{self.base_url.rstrip('/')}/chat/completions"


def load_dotenv(path: str | Path = ".env") -> dict[str, str]:
    """Load simple KEY=VALUE pairs from a .env file into os.environ.

    Existing environment variables win. Quoted values are supported, but this
    is deliberately not a full shell parser.
    """

    dotenv_path = Path(path)
    loaded: dict[str, str] = {}
    if not dotenv_path.exists():
        return loaded

    for raw_line in dotenv_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value
            loaded[key] = value
    return loaded


def _get_float(env: Mapping[str, str], key: str, default: float) -> float:
    value = env.get(key)
    if value is None or value == "":
        return default
    return float(value)


def _get_int(env: Mapping[str, str], key: str, default: int) -> int:
    value = env.get(key)
    if value is None or value == "":
        return default
    return int(value)


def load_config(dotenv_path: str | Path | None = ".env") -> LLMConfig:
    """Build LLMConfig from environment variables.

    Supported environment variables:
    - LLM_API_KEY or OPENAI_API_KEY
    - LLM_MODEL
    - LLM_BASE_URL
    - LLM_TIMEOUT_SECONDS
    - LLM_MAX_RETRIES
    - LLM_RETRY_BACKOFF_SECONDS
    - LLM_TEMPERATURE
    - LLM_MAX_TOKENS
    - LLM_LOG_DIR
    - LLM_JSON_RESPONSE_FORMAT: auto, json_schema, or json_object
    """

    if dotenv_path is not None:
        load_dotenv(dotenv_path)

    env = os.environ
    api_key = env.get("LLM_API_KEY") or env.get("OPENAI_API_KEY") or ""
    max_tokens_value = env.get("LLM_MAX_TOKENS")

    return LLMConfig(
        api_key=api_key,
        model=env.get("LLM_MODEL", DEFAULT_MODEL),
        base_url=env.get("LLM_BASE_URL", DEFAULT_BASE_URL),
        timeout_seconds=_get_float(env, "LLM_TIMEOUT_SECONDS", 30.0),
        max_retries=_get_int(env, "LLM_MAX_RETRIES", 2),
        retry_backoff_seconds=_get_float(env, "LLM_RETRY_BACKOFF_SECONDS", 0.8),
        temperature=_get_float(env, "LLM_TEMPERATURE", 0.2),
        max_tokens=int(max_tokens_value) if max_tokens_value else None,
        log_dir=Path(env.get("LLM_LOG_DIR", "logs")),
        json_response_format=env.get("LLM_JSON_RESPONSE_FORMAT", "auto"),
    )
