# LLM 调用流程笔记

## 1. 为什么要封装 LLM Client

在 Agent 系统里，模型调用是基础设施，不是业务逻辑。业务代码不应该到处直接拼 HTTP 请求、手写 headers、处理重试和统计。封装 LLM Client 的目的，是给上层 Agent 暴露一个稳定接口：

```python
client.chat_text("解释什么是 Routing")
client.chat_json("判断用户意图", json_schema=ROUTING_SCHEMA)
```

这样 Router、Tool Executor、Memory、Planner 都可以复用同一个模型调用层。

## 2. 一次完整调用的生命周期

```mermaid
flowchart TD
    A["业务层发起请求"] --> B["加载配置"]
    B --> C["构造 messages"]
    C --> D["选择输出格式"]
    D --> E["发送 HTTP 请求"]
    E --> F{"是否成功"}
    F -- "是" --> G["解析 content"]
    G --> H["提取 usage"]
    H --> I["记录成功日志"]
    I --> J["返回 LLMResponse"]
    F -- "否" --> K{"是否可重试"}
    K -- "是" --> L["指数退避等待"]
    L --> E
    K -- "否" --> M["记录错误日志并抛异常"]
```

## 3. Prompt 与 Messages

LLM Client 不应该只接收一个字符串。Agent 通常至少需要三类上下文：

- `system`: 定义角色、边界、输出约束
- `user`: 用户当前输入
- `assistant`: 历史回复，用于多轮上下文

示例：

```python
messages = [
    ChatMessage("system", "你是一个严谨的 Agent Router。"),
    ChatMessage("user", "帮我生成一个代码项目。"),
]
```

## 4. JSON 输出

JSON 输出是 Agent 工程里的关键能力，因为后续流程需要稳定读取字段，而不是解析自然语言。

推荐做法：

- system prompt 明确要求只返回 JSON
- API 层启用 `response_format`
- 客户端用 `json.loads()` 解析
- 解析失败抛出明确异常，而不是静默吞掉

示例 schema：

```python
ROUTING_SCHEMA = {
    "name": "routing_decision",
    "strict": True,
    "schema": {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "intent": {"type": "string"},
            "confidence": {"type": "number"},
            "reason": {"type": "string"},
            "next_step": {"type": "string"},
        },
        "required": ["intent", "confidence", "reason", "next_step"],
    },
}
```

## 5. Retry 策略

不是所有错误都应该重试。

适合重试：

- `429`: rate limit
- `500/502/503/504`: 服务端临时异常
- 网络瞬断

不适合重试：

- `400`: 请求格式错误
- `401`: API Key 错误
- `403`: 权限不足
- JSON 解析失败，除非你有“修复输出”的二次调用流程

本项目使用简单指数退避：

```python
sleep = retry_backoff_seconds * (2 ** attempt)
```

## 6. Timeout

Agent 不能无限等待模型。Timeout 应该是配置项，因为不同任务的容忍度不同：

- Router: 通常 5-15 秒
- 普通问答: 15-30 秒
- 长文生成: 60 秒以上

如果 Router 超时，上层可以选择 fallback 路由，例如交给默认问答流程或人工确认。

## 7. Token 与耗时统计

统计至少要包含：

- `elapsed_ms`: 端到端耗时
- `prompt_tokens`: 输入 token
- `completion_tokens`: 输出 token
- `total_tokens`: 总 token
- `retry_count`: 重试次数

这些字段可以帮助你回答三个工程问题：

1. 慢在哪里？
2. 贵在哪里？
3. 哪些 prompt 或流程不稳定？

## 8. 日志记录

建议使用 JSON Lines，因为它方便 grep、脚本分析和导入日志系统。

一次成功日志示例：

```json
{
  "event": "llm.request.success",
  "request_id": "uuid",
  "model": "gpt-4.1-mini",
  "elapsed_ms": 1200,
  "retry_count": 0,
  "total_tokens": 234
}
```

注意：生产日志里不要记录完整用户隐私内容和 API Key。学习阶段可以记录 message 数量、模型名、耗时和 token。

## 9. 与 Agent 架构的关系

LLM Client 是底座。它上面通常会长出这些模块：

- Router: 判断任务交给谁
- Planner: 拆解多步任务
- Tool Executor: 调用外部工具
- Memory: 读写长期或短期记忆
- Evaluator: 检查结果是否满足要求

今天先把 Client 做扎实，后续 Routing 才不会把错误处理、日志统计和模型调用混在一起。
