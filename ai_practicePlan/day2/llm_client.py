"""A small, production-shaped LLM client for Agent learning.

It supports:
- plain text chat
- JSON output
- timeout and retry
- request logging
- basic token and latency statistics
"""

from __future__ import annotations

import json
import logging
import time
import uuid
from dataclasses import dataclass
from typing import Any, Iterable, Literal
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from config import LLMConfig, load_config
from logger import log_event, setup_logger


MessageRole = Literal["system", "user", "assistant", "tool"]


@dataclass(frozen=True)
class ChatMessage:
    role: MessageRole
    content: str

    def as_dict(self) -> dict[str, str]:
        return {"role": self.role, "content": self.content}


@dataclass(frozen=True)
class TokenUsage:
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    estimated: bool = False


@dataclass(frozen=True)
class RequestStats:
    request_id: str
    model: str
    elapsed_ms: int
    retry_count: int
    usage: TokenUsage


@dataclass(frozen=True)
class LLMResponse:
    content: str
    raw: dict[str, Any]
    stats: RequestStats


class LLMClientError(RuntimeError):
    """Base error for the LLM client."""


class LLMHTTPError(LLMClientError):
    """Raised for non-successful HTTP responses."""

    def __init__(self, status_code: int, body: str):
        super().__init__(f"LLM HTTP error {status_code}: {body[:500]}")
        self.status_code = status_code
        self.body = body


class LLMJSONOutputError(LLMClientError):
    """Raised when JSON output cannot be parsed."""


class LLMClient:
    def __init__(
        self,
        config: LLMConfig | None = None,
        logger: logging.Logger | None = None,
    ) -> None:
        self.config = config or load_config()
        self.logger = logger or setup_logger(log_dir=self.config.log_dir)

    def chat(
        self,
        messages: Iterable[ChatMessage | dict[str, str]],
        *,
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        response_format: dict[str, Any] | None = None,
        request_id: str | None = None,
    ) -> LLMResponse:
        """Call the chat completion endpoint and return plain text content."""

        if not self.config.api_key:
            raise LLMClientError(
                "Missing API key. Set LLM_API_KEY or OPENAI_API_KEY in your environment."
            )

        request_id = request_id or str(uuid.uuid4())
        normalized_messages = self._normalize_messages(messages)
        payload: dict[str, Any] = {
            "model": model or self.config.model,
            "messages": normalized_messages,
            "temperature": self.config.temperature if temperature is None else temperature,
        }
        final_max_tokens = max_tokens if max_tokens is not None else self.config.max_tokens
        if final_max_tokens is not None:
            payload["max_tokens"] = final_max_tokens
        if response_format is not None:
            payload["response_format"] = response_format

        started = time.perf_counter()
        last_error: Exception | None = None

        for attempt in range(self.config.max_retries + 1):
            try:
                log_event(
                    self.logger,
                    "llm.request.start",
                    {
                        "request_id": request_id,
                        "model": payload["model"],
                        "attempt": attempt + 1,
                        "message_count": len(normalized_messages),
                        "json_mode": response_format is not None,
                    },
                )
                raw = self._post_json(payload)
                elapsed_ms = int((time.perf_counter() - started) * 1000)
                content = self._extract_content(raw)
                usage = self._extract_usage(raw, normalized_messages, content)
                stats = RequestStats(
                    request_id=request_id,
                    model=payload["model"],
                    elapsed_ms=elapsed_ms,
                    retry_count=attempt,
                    usage=usage,
                )
                log_event(
                    self.logger,
                    "llm.request.success",
                    {
                        "request_id": request_id,
                        "model": payload["model"],
                        "elapsed_ms": elapsed_ms,
                        "retry_count": attempt,
                        "prompt_tokens": usage.prompt_tokens,
                        "completion_tokens": usage.completion_tokens,
                        "total_tokens": usage.total_tokens,
                        "estimated_tokens": usage.estimated,
                    },
                )
                return LLMResponse(content=content, raw=raw, stats=stats)
            except Exception as exc:
                last_error = exc
                should_retry = attempt < self.config.max_retries and self._is_retryable(exc)
                log_event(
                    self.logger,
                    "llm.request.error",
                    {
                        "request_id": request_id,
                        "attempt": attempt + 1,
                        "retrying": should_retry,
                        "error_type": type(exc).__name__,
                        "error": str(exc),
                    },
                    level=logging.WARNING,
                )
                if not should_retry:
                    break
                time.sleep(self.config.retry_backoff_seconds * (2**attempt))

        raise LLMClientError(f"LLM request failed: {last_error}") from last_error

    def chat_text(
        self,
        prompt: str,
        *,
        system_prompt: str = "You are a helpful AI assistant.",
        **kwargs: Any,
    ) -> LLMResponse:
        """Convenience method for a single-turn text request."""

        return self.chat(
            [
                ChatMessage("system", system_prompt),
                ChatMessage("user", prompt),
            ],
            **kwargs,
        )

    def chat_json(
        self,
        prompt: str,
        *,
        system_prompt: str = (
            "You are a precise assistant. Return only valid JSON. "
            "Do not wrap the answer in Markdown."
        ),
        json_schema: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> tuple[dict[str, Any] | list[Any], LLMResponse]:
        """Request and parse JSON output.

        If json_schema is provided, it is sent using OpenAI-compatible
        structured output format when the configured provider supports it.
        DeepSeek currently supports json_object but not json_schema for final
        assistant messages, so schema details are included in the prompt.
        """

        json_mode = self._resolve_json_response_format(json_schema)
        response_format = (
            {
                "type": "json_schema",
                "json_schema": {
                    "name": json_schema.get("name", "agent_json_output"),
                    "schema": json_schema.get("schema", json_schema),
                    "strict": json_schema.get("strict", True),
                },
            }
            if json_schema and json_mode == "json_schema"
            else {"type": "json_object"}
        )
        final_prompt = prompt
        if json_schema and json_mode == "json_object":
            final_prompt = (
                f"{prompt}\n\n"
                "Return a JSON object that follows this JSON Schema. "
                "Do not include Markdown fences or explanatory text.\n"
                f"{json.dumps(json_schema.get('schema', json_schema), ensure_ascii=False)}"
            )

        response = self.chat(
            [
                ChatMessage("system", system_prompt),
                ChatMessage("user", final_prompt),
            ],
            response_format=response_format,
            **kwargs,
        )
        try:
            return json.loads(response.content), response
        except json.JSONDecodeError as exc:
            raise LLMJSONOutputError(
                f"Model returned invalid JSON for request {response.stats.request_id}: "
                f"{response.content[:500]}"
            ) from exc

    def _post_json(self, payload: dict[str, Any]) -> dict[str, Any]:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        request = Request(
            self.config.chat_completions_url,
            data=data,
            method="POST",
            headers={
                "Authorization": f"Bearer {self.config.api_key}",
                "Content-Type": "application/json",
            },
        )
        try:
            with urlopen(request, timeout=self.config.timeout_seconds) as response:
                body = response.read().decode("utf-8")
                return json.loads(body)
        except HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            raise LLMHTTPError(exc.code, body) from exc
        except URLError as exc:
            raise LLMClientError(f"Network error: {exc}") from exc
        except TimeoutError as exc:
            raise LLMClientError(f"Request timed out after {self.config.timeout_seconds}s") from exc

    @staticmethod
    def _normalize_messages(
        messages: Iterable[ChatMessage | dict[str, str]],
    ) -> list[dict[str, str]]:
        normalized: list[dict[str, str]] = []
        for message in messages:
            if isinstance(message, ChatMessage):
                normalized.append(message.as_dict())
            else:
                normalized.append({"role": message["role"], "content": message["content"]})
        if not normalized:
            raise ValueError("messages cannot be empty")
        return normalized

    def _resolve_json_response_format(self, json_schema: dict[str, Any] | None) -> str:
        configured = self.config.json_response_format.strip().lower()
        if configured not in {"auto", "json_schema", "json_object"}:
            raise LLMClientError(
                "LLM_JSON_RESPONSE_FORMAT must be one of: auto, json_schema, json_object"
            )
        if configured != "auto":
            return configured
        if not json_schema:
            return "json_object"
        if "deepseek" in self.config.base_url.lower():
            return "json_object"
        return "json_schema"

    @staticmethod
    def _extract_content(raw: dict[str, Any]) -> str:
        try:
            return raw["choices"][0]["message"]["content"] or ""
        except (KeyError, IndexError, TypeError) as exc:
            raise LLMClientError(f"Unexpected LLM response shape: {raw}") from exc

    @staticmethod
    def _extract_usage(
        raw: dict[str, Any],
        messages: list[dict[str, str]],
        content: str,
    ) -> TokenUsage:
        usage = raw.get("usage")
        if isinstance(usage, dict):
            prompt = int(usage.get("prompt_tokens", 0))
            completion = int(usage.get("completion_tokens", 0))
            total = int(usage.get("total_tokens", prompt + completion))
            return TokenUsage(prompt, completion, total, estimated=False)

        prompt_chars = sum(len(item.get("content", "")) for item in messages)
        prompt = max(1, prompt_chars // 4)
        completion = max(1, len(content) // 4)
        return TokenUsage(prompt, completion, prompt + completion, estimated=True)

    @staticmethod
    def _is_retryable(exc: Exception) -> bool:
        if isinstance(exc, LLMHTTPError):
            return exc.status_code in {408, 409, 425, 429, 500, 502, 503, 504}
        return isinstance(exc, LLMClientError) and "Network error" in str(exc)
