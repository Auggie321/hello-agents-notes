#!/usr/bin/env python3
"""A small rule-based customer-service router.

Routes customer utterances to one of:
- order_agent
- refund_agent
- tech_agent
- fallback_agent
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Rule:
    intent: str
    agent: str
    keywords: tuple[str, ...]
    patterns: tuple[re.Pattern[str], ...]
    priority: int


RULES: tuple[Rule, ...] = (
    Rule(
        intent="refund",
        agent="refund_agent",
        keywords=(
            "退款",
            "退钱",
            "返款",
            "退货",
            "换货",
            "退换",
            "取消订单",
            "撤销订单",
            "不想要",
            "七天无理由",
        ),
        patterns=(
            re.compile(r"(怎么|如何|我要|申请).{0,8}(退款|退货|换货|退换)"),
            re.compile(r"(退款|退货|返款).{0,10}(没到账|多久|失败|进度)"),
        ),
        priority=30,
    ),
    Rule(
        intent="order",
        agent="order_agent",
        keywords=(
            "查订单",
            "订单",
            "订单号",
            "物流",
            "快递",
            "发货",
            "包裹",
            "收货",
            "配送",
            "到哪",
            "到哪里",
            "改地址",
            "修改地址",
        ),
        patterns=(
            re.compile(r"(查|查询|看).{0,6}(订单|物流|快递|包裹)"),
            re.compile(r"(订单|快递|包裹).{0,10}(到哪|到哪里|进度|状态|发货|配送)"),
            re.compile(r"订单号[:：]?\s*[a-zA-Z0-9-]{4,}"),
        ),
        priority=20,
    ),
    Rule(
        intent="technical_issue",
        agent="tech_agent",
        keywords=(
            "技术问题",
            "报错",
            "错误",
            "登录不上",
            "无法登录",
            "闪退",
            "卡住",
            "打不开",
            "系统异常",
            "bug",
            "api",
            "接口",
            "密码",
            "验证码",
            "支付失败",
        ),
        patterns=(
            re.compile(r"(登录|支付|验证码|页面|系统|接口).{0,10}(失败|异常|报错|错误|打不开|卡住)"),
            re.compile(r"(app|小程序|网页|网站).{0,8}(闪退|打不开|卡住|白屏)"),
        ),
        priority=10,
    ),
)

FALLBACK_RESULT = {
    "intent": "fallback",
    "agent": "fallback_agent",
    "confidence": 0.2,
    "matched_rule": None,
    "reason": "No keyword or regex rule matched.",
}


def normalize(text: str) -> str:
    """Normalize text for simple Chinese/English matching."""
    return re.sub(r"\s+", "", text.strip().lower())


def score_rule(text: str, rule: Rule) -> tuple[float, list[str]]:
    """Return a confidence score and matched evidence for one rule."""
    evidence: list[str] = []
    score = 0.0

    for keyword in rule.keywords:
        if keyword.lower() in text:
            evidence.append(f"keyword:{keyword}")
            score += 0.18

    for pattern in rule.patterns:
        if pattern.search(text):
            evidence.append(f"regex:{pattern.pattern}")
            score += 0.35

    if not evidence:
        return 0.0, []

    # Confidence is intentionally simple and explainable for learning.
    confidence = min(0.55 + score, 0.98)
    return confidence, evidence


def route(text: str) -> dict[str, Any]:
    """Route one user input to an agent using deterministic rules."""
    normalized = normalize(text)
    if not normalized:
        return FALLBACK_RESULT | {"input": text}

    candidates: list[dict[str, Any]] = []
    for rule in RULES:
        confidence, evidence = score_rule(normalized, rule)
        if confidence > 0:
            candidates.append(
                {
                    "input": text,
                    "intent": rule.intent,
                    "agent": rule.agent,
                    "confidence": round(confidence, 2),
                    "matched_rule": evidence,
                    "priority": rule.priority,
                    "reason": f"Matched {len(evidence)} evidence item(s).",
                }
            )

    if not candidates:
        return FALLBACK_RESULT | {"input": text}

    candidates.sort(key=lambda item: (item["confidence"], item["priority"]), reverse=True)
    best = candidates[0]
    best.pop("priority", None)
    return best


def evaluate_cases(case_file: str | Path) -> dict[str, Any]:
    """Evaluate a router_cases.json file."""
    cases = json.loads(Path(case_file).read_text(encoding="utf-8"))
    results = []
    correct = 0

    for case in cases:
        prediction = route(case["input"])
        passed = prediction["agent"] == case["expected_agent"]
        correct += int(passed)
        results.append(
            {
                "input": case["input"],
                "expected_agent": case["expected_agent"],
                "predicted_agent": prediction["agent"],
                "confidence": prediction["confidence"],
                "passed": passed,
                "matched_rule": prediction["matched_rule"],
            }
        )

    return {
        "total": len(cases),
        "correct": correct,
        "accuracy": round(correct / len(cases), 4) if cases else 0,
        "results": results,
    }


def main() -> None:
    case_path = Path(__file__).with_name("router_cases.json")
    if case_path.exists():
        report = evaluate_cases(case_path)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    while True:
        text = input("user> ").strip()
        if text in {"q", "quit", "exit"}:
            break
        print(json.dumps(route(text), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
