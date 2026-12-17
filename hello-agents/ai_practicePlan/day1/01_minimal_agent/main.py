from __future__ import annotations

import ast
import operator
import re
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Callable


Message = dict[str, Any]
LLMResponse = dict[str, Any]

@dataclass
class AgentState:
    messages: list[Message] = field(default_factory=list)
    step_count: int = 0
    max_steps: int = 3
    tools: dict[str, Callable[..., str]] = field(default_factory=dict)


def calculator(expression: str) -> str:
    """Evaluate a small arithmetic expression without using eval."""
    allowed_binary_ops = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
    }
    allowed_unary_ops = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    def evaluate(node: ast.AST) -> float:
        if isinstance(node, ast.Expression):
            return evaluate(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in allowed_binary_ops:
            left = evaluate(node.left)
            right = evaluate(node.right)
            return allowed_binary_ops[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed_unary_ops:
            return allowed_unary_ops[type(node.op)](evaluate(node.operand))
        raise ValueError("Only numbers and +, -, *, /, //, %, ** are allowed.")

    tree = ast.parse(expression, mode="eval")
    result = evaluate(tree)
    return str(result)

def get_time() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def extract_expression(text: str) -> str | None:
    """Extract the arithmetic expression from the text."""
    match = re.search(r"Calculate:\s*(.*)", text, re.IGNORECASE)
    if match:
        expression = match.group(1).strip()
    else:
        expression = text.strip()
    return expression if any(char.isdigit() for char in expression) else None


def last_message(messages: list[Message], role: str) -> Message | None:
    for message in reversed(messages):
        if message.get("role") == role:
            return message
    return None

def llm_call(messages: list[Message], tools: dict[str, Callable[..., str]]) -> LLMResponse:
    """Mock LLM call that uses the last user message and tools."""
    user_message = last_message(messages, "user")
    user_text = str(user_message["content"]) if user_message else ""
    lowered = user_text.lower()

    observation = last_message(messages, "observation")
    if observation:
        if "loop forever" in lowered or "循环" in user_text:
            return {"type": "tool_call", "tool": "get_time", "args": {}}
        
        tool_name = observation.get("tool", "tool")
        content = observation.get("content", "")
        if content.startswith("ERROR:"):
            return {
                "type": "final",
                "content": f"Observed an error from {tool_name}: {content}"
            }
        return {
            "type": "final",
            "content": f"Observed a result from {tool_name}: {content}"
        }

    if "unknown tool" in lowered or "未知工具" in user_text:
        return {"type": "tool_call", "tool": "non_existent_tool", "args": {"city": "Shanghai"}}
    if "bad args" in lowered or "bad arguments" in lowered or "错误参数" in user_text:
        return {"type": "tool_call", "tool": "calculator", "args": {}}
    if "loop forever" in lowered or "循环" in user_text:
        return {"type": "tool_call", "tool": "get_time", "args": {}}

    if any(keyword in lowered for keyword in ["time", "clock", "date"]) or any(
        keyword in user_text for keyword in ["时间", "日期", "时钟"]
    ):
        return {"type": "tool_call", "tool": "get_time", "args": {}}

    if any(keyword in user_text for keyword in ["计算", "算一下", "多少"]) or any(
        operator_symbol in user_text for operator_symbol in ["+", "-", "*", "/", "%", "**"]
    ):
        expression = extract_expression(user_text)
        if expression:
            return {
                "type": "tool_call",
                "tool": "calculator",
                "args": {"expression": expression},
            }
        
        return {
            "type": "final",
            "content": "I couldn't find a valid expression to calculate.",
        }

    return {
        "type": "final",
        "content": "I can help with time/date questions or arithmetic calculations.",
    }

def execute_tool(
        tools: dict[str, Callable[..., str]], tool_name: str, args: dict[str, Any]
) -> str:
    if tool_name not in tools:
        raise ValueError(f"Tool '{tool_name}' not found.")
    tool = tools[tool_name]
    return tool(**args)

def run_agent(user_input: str, *, max_steps: int = 3) -> str:
    state = AgentState(max_steps=max_steps)
    state.tools = {
        "calculator": calculator,
        "get_time": get_time,
    }
    state.messages.append({"role": "user", "content": user_input})

    for _ in range(state.max_steps):
        response = llm_call(state.messages, state.tools)
        if response["type"] == "final":
            return response["content"]
        elif response["type"] == "tool_call":
            tool_name = response["tool"]
            args = response.get("args", {})
            try:
                result = execute_tool(state.tools, tool_name, args)
                state.messages.append({
                    "role": "observation",
                    "tool": tool_name,
                    "content": result,
                })
            except Exception as e:
                state.messages.append({
                    "role": "observation",
                    "tool": tool_name,
                    "content": f"ERROR: {str(e)}",
                })
        else:
            raise ValueError(f"Unknown response type: {response['type']}")

    return "Reached maximum steps without a final answer."

def main() -> None:
    print("Agent is ready. Type 'exit', 'quit', or 'q' to stop.")
    while True:
        try:
            user_input = input("\nUser input: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break

        if user_input.lower() in {"exit", "quit", "q"}:
            print("Bye.")
            break
        if not user_input:
            continue

        result = run_agent(user_input)
        print(f"Agent response: {result}")


if __name__ == "__main__":    
    main()
