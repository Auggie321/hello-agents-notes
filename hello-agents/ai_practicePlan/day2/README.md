# Day 2: 封装 LLM Client

本项目是 AI Agent 学习 Day 2 的代码产物，目标是把“调用一次模型”拆成可维护的工程模块：

- `config.py`: 读取模型、API Key、超时、重试、日志目录等配置
- `logger.py`: 输出结构化 JSON Lines 请求日志
- `llm_client.py`: 封装文本调用、JSON 调用、异常重试、超时、token 与耗时统计
- `examples/json_output_demo.py`: 演示 JSON 输出和 Routing 决策格式
- `docs/llm_call_flow_notes.md`: LLM 调用流程笔记
- `docs/routing_notes.md`: Routing 学习笔记
- `docs/temperature_notes.md`: Temperature 参数调优笔记
- `docs/references.md`: 参考资料和阅读顺序

## 快速运行

无需 API Key 先跑 mock：

```bash
python examples/json_output_demo.py --mock
```

真实模型调用（PowerShell）：

```powershell
$env:OPENAI_API_KEY="你的 API Key"
python examples/json_output_demo.py
```

可选环境变量（PowerShell）：

```powershell
$env:LLM_MODEL="gpt-4.1-mini"
$env:LLM_BASE_URL="https://api.openai.com/v1"
$env:LLM_TIMEOUT_SECONDS="30"
$env:LLM_MAX_RETRIES="2"
$env:LLM_LOG_DIR="logs"
$env:LLM_JSON_RESPONSE_FORMAT="auto"
```

也可以创建 `.env` 文件：

```env
OPENAI_API_KEY=你的 API Key
LLM_MODEL=gpt-4.1-mini
LLM_BASE_URL=https://api.openai.com/v1
```

DeepSeek 示例：

```env
OPENAI_API_KEY=你的 DeepSeek API Key
LLM_MODEL=deepseek-v4-flash
LLM_BASE_URL=https://api.deepseek.com
LLM_JSON_RESPONSE_FORMAT=auto
```

说明：DeepSeek 当前 Chat Completions 的 `response_format` 支持 `text` 和 `json_object`，不支持 OpenAI 风格的 `json_schema` 最终消息格式。本项目在 `auto` 模式下会自动对 DeepSeek 使用 `json_object`，并把 JSON Schema 写入 prompt 作为约束。

## 今日重点

真正可用的 LLM Client 不只是 `chat()`：

1. 统一配置入口，避免 API Key、模型名散落在业务代码里。
2. 明确 message 结构，把 system/user/assistant 历史当成一等对象。
3. 对 JSON 输出施加约束，并在客户端做解析失败处理。
4. 对 429、5xx、网络瞬断做指数退避重试。
5. 对每次请求记录 request id、耗时、重试次数、token 使用量。
6. 把错误变成上层 Agent 能理解的异常类型。

## 建议学习顺序

1. 先读 `config.py`，理解配置边界。
2. 再读 `logger.py`，理解请求日志为什么要结构化。
3. 最后读 `llm_client.py`，顺着 `chat_text()` 和 `chat_json()` 进入主流程。
4. 运行 `examples/json_output_demo.py --mock`，观察输出结构。
5. 配置 API Key 后运行真实调用，查看 `logs/llm_requests.jsonl`。
