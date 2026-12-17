"""Structured logging utilities for LLM requests."""

from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class JsonLineFormatter(logging.Formatter):
    """Format LogRecord instances as JSON Lines."""

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }

        extra_payload = getattr(record, "payload", None)
        if isinstance(extra_payload, dict):
            payload.update(extra_payload)

        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)

        return json.dumps(payload, ensure_ascii=False, default=str)


def setup_logger(
    name: str = "ai_agent.llm",
    log_dir: str | Path = "logs",
    log_file: str = "llm_requests.jsonl",
    level: int = logging.INFO,
) -> logging.Logger:
    """Create a logger that writes request events to stdout and JSONL file."""

    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.propagate = False

    if logger.handlers:
        return logger

    path = Path(log_dir)
    path.mkdir(parents=True, exist_ok=True)

    formatter = JsonLineFormatter()
    file_handler = logging.FileHandler(path / log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)
    file_handler.setLevel(level)

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)
    stream_handler.setLevel(level)

    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    return logger


def log_event(
    logger: logging.Logger,
    event: str,
    payload: dict[str, Any] | None = None,
    level: int = logging.INFO,
) -> None:
    """Emit one structured event."""

    logger.log(level, event, extra={"payload": {"event": event, **(payload or {})}})
