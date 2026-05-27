# Day 1 Glossary: Minimal AI Agent

## Agent

能在状态中循环调用模型和工具，直到完成任务或触发终止条件的程序。Day 1 可以先把 Agent 理解成一段受控循环，而不是一个神秘框架。

## LLM

Large Language Model，负责理解输入、生成回答、选择下一步动作的模型。在最小 Agent 中，LLM 不直接执行工具，只返回“最终回答”或“工具调用请求”。

## Message

传给模型的上下文单元，通常包含 `role` 和 `content`。常见 role 有 `system`、`user`、`assistant`、`tool` 或本示例中的 `observation`。

## System Prompt

定义模型行为边界、输出格式、工具使用规则的高优先级指令。例如：要求模型只返回 `final` 或 `tool_call` 两种 JSON 结构。

## Tool

应用暴露给模型选择的外部能力，例如计算器、查时间、搜索、读文件、调用 API。工具由应用代码真正执行。

## Tool Call

模型请求应用执行某个工具的结构化指令。例如：

```json
{"type": "tool_call", "tool": "calculator", "args": {"expression": "2+3*4"}}
```

## Observation

工具执行后的结果。应用把 observation 追加回状态中，再交给模型做下一轮判断。

## Agent Loop

模型选择动作、应用执行动作、观察结果、继续判断或结束的循环：

```text
输入 -> LLM 思考 -> 选择动作 -> 执行动作 -> 观察结果 -> 继续或结束
```

## State

Agent 运行期间保存的上下文。本示例中的 state 至少包含 `messages`、`step_count`、`max_steps`、`tools`。

## Termination

Agent 停止运行的条件，例如模型返回 `final`、达到 `max_steps`、工具失败不可恢复，或用户退出 CLI。

## 推荐阅读

- OpenAI Function Calling / Tool Calling: <https://platform.openai.com/docs/guides/function-calling>
- ReAct: Synergizing Reasoning and Acting in Language Models: <https://arxiv.org/abs/2210.03629>
- OpenAI Agents SDK: <https://openai.github.io/openai-agents-python/>
- OpenAI Cookbook function calling examples: <https://cookbook.openai.com/examples/how_to_call_functions_with_chat_models>
- A practical guide to building agents: <https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf>
- LangGraph Agents Overview: <https://langchain-ai.github.io/langgraph/agents/agents/>
