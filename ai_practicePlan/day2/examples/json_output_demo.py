"""Demo: request structured JSON from the LLM client.

Run with a real API key:
    python examples/json_output_demo.py

Run without network/API key:
    python examples/json_output_demo.py --mock
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from config import load_config
from llm_client import LLMClient, LLMResponse, RequestStats, TokenUsage
from logger import setup_logger


ROUTING_SCHEMA: dict[str, Any] = {
    "name": "routing_decision",
    "strict": True,
    "schema": {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "intent": {
                "type": "string",
                "enum": ["answer_question", "write_code", "search_docs", "handoff_human"],
            },
            "confidence": {"type": "number", "minimum": 0, "maximum": 1},
            "reason": {"type": "string"},
            "next_step": {"type": "string"},
        },
        "required": ["intent", "confidence", "reason", "next_step"],
    },
}


def run_mock() -> None:
    parsed = {
        "intent": "write_code",
        "confidence": 0.91,
        "reason": "用户要求实现 llm_client.py、config.py 和 logger.py。",
        "next_step": "调用 coding agent 生成并验证代码产物。",
    }
    response = LLMResponse(
        content=json.dumps(parsed, ensure_ascii=False),
        raw={"mock": True},
        stats=RequestStats(
            request_id="mock-request",
            model="mock-model",
            elapsed_ms=3,
            retry_count=0,
            usage=TokenUsage(prompt_tokens=32, completion_tokens=48, total_tokens=80, estimated=True),
        ),
    )
    print_result(parsed, response)


def print_result(parsed: dict[str, Any], response: LLMResponse) -> None:
    print("Parsed JSON:")
    print(json.dumps(parsed, ensure_ascii=False, indent=2))
    print("\nStats:")
    print(
        json.dumps(
            {
                "request_id": response.stats.request_id,
                "model": response.stats.model,
                "elapsed_ms": response.stats.elapsed_ms,
                "retry_count": response.stats.retry_count,
                "total_tokens": response.stats.usage.total_tokens,
                "estimated_tokens": response.stats.usage.estimated,
            },
            ensure_ascii=False,
            indent=2,
        )
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mock", action="store_true", help="Run without calling a real model.")
    args = parser.parse_args()

    if args.mock:
        run_mock()
        return

    config = load_config()
    logger = setup_logger(log_dir=config.log_dir)
    client = LLMClient(config=config, logger=logger)

    prompt = (
        "用户说：'帮我把今天的 Agent 学习计划整理成代码和笔记。'\n"
        "请判断这个请求应该路由到哪类处理流程。"
    )
    parsed, response = client.chat_json(prompt, json_schema=ROUTING_SCHEMA)
    print_result(parsed, response)


if __name__ == "__main__":
    main()
