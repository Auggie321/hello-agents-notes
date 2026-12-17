# 参考资料

## 官方资料

- [OpenAI Chat Completions API Reference](https://platform.openai.com/docs/api-reference/chat/create): 理解 `messages`、`model`、`response_format`、`usage` 等请求和响应字段。本项目采用 Chat Completions 形态，主要是为了学习 message 历史和兼容 OpenAI-compatible 服务。
- [OpenAI Structured Outputs Guide](https://platform.openai.com/docs/guides/structured-outputs): 理解为什么 Agent 工程里要用 JSON Schema 约束模型输出，尤其适合 Routing、Tool Calling 前的结构化决策。
- [OpenAI Text Generation Guide](https://platform.openai.com/docs/guides/text): 理解文本生成任务的基本输入输出模式。官方资料也提示新项目可优先关注 Responses API。
- [DeepSeek Chat Completion API Reference](https://api-docs.deepseek.com/api/create-chat-completion): DeepSeek 的 OpenAI-compatible Chat API。注意它当前的 `response_format` 只列出 `text` 和 `json_object`，不等同于 OpenAI 的 `json_schema` structured output。
- [DeepSeek Models API Reference](https://api-docs.deepseek.com/api/list-models): 查看当前可用模型 ID，例如 `deepseek-v4-flash` 和 `deepseek-v4-pro`。

## Python 标准库

- [logging](https://docs.python.org/3/library/logging.html): 本项目用它实现结构化 JSON Lines 日志。
- [dataclasses](https://docs.python.org/3/library/dataclasses.html): 用于定义 `LLMConfig`、`ChatMessage`、`LLMResponse` 等清晰的数据结构。
- [urllib.request](https://docs.python.org/3/library/urllib.request.html): 本项目用标准库直接发 HTTP 请求，帮助你看清 SDK 背后的调用本质。
- [json](https://docs.python.org/3/library/json.html): 用于请求体序列化和模型 JSON 输出解析。

## 建议阅读顺序

1. 先看 Chat Completions 的请求和响应结构，重点关注 `messages` 与 `usage`。
2. 再看 Structured Outputs，理解 JSON Schema 如何提升 Router 的稳定性。
3. 回到本项目的 `llm_client.py`，把官方字段映射到本地数据结构。
4. 最后阅读 `docs/routing_notes.md`，思考如何把 JSON 输出接到 Agent 调度层。

## 学习提醒

本项目是 Day 2 的“底层调用封装”练习，不追求覆盖所有 API 能力。后续可以继续扩展：

- streaming 输出
- tool calling
- response cache
- budget guard
- prompt template registry
- Router 与 Tool Executor 的完整闭环
