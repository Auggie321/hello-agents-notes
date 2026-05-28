# Routing 学习笔记

Routing 是 AI Agent 的调度决策层：它根据用户输入、当前状态、工具可用性和模型判断，把任务交给不同流程、工具或子 Agent。

## 1. Routing 解决什么问题

没有 Routing 的 Agent 通常会变成一个巨大 prompt：所有能力都塞在一起，模型每次都要“自己想应该做什么”。这会带来三个问题：

- 成本高：每次都携带过多上下文
- 不稳定：模型可能选错工具或跳步骤
- 难观测：你不知道为什么走了某条路径

Routing 的价值是把“决策”显式化。

## 2. 常见路由目标

```text
用户输入
  -> 普通问答
  -> 代码生成
  -> 文档检索
  -> 工具调用
  -> 多步 Planner
  -> 子 Agent
  -> 人工处理
```

## 3. 三种基础 Routing 方式

### 规则路由

适合明确、稳定、低成本的判断。

```python
if "报错" in user_input or "traceback" in user_input.lower():
    route = "debug_code"
elif user_input.endswith("?"):
    route = "answer_question"
```

优点是快、便宜、可解释。缺点是覆盖不了复杂语义。

### 模型路由

适合语义复杂、规则难写的场景。关键是要求模型输出结构化 JSON。

```json
{
  "intent": "write_code",
  "confidence": 0.91,
  "reason": "用户明确要求实现文件",
  "next_step": "调用 coding workflow"
}
```

### 混合路由

实际项目里最常见：

1. 先用规则拦截高确定性请求
2. 再用模型判断复杂意图
3. 低置信度时 fallback 到澄清问题或人工处理

## 4. Router 输出字段设计

建议至少包含：

- `route`: 要走的流程
- `confidence`: 置信度
- `reason`: 简短原因，便于日志审计
- `required_tools`: 可能需要的工具
- `next_action`: 下一步动作

不要只返回一个字符串 route。没有原因和置信度，你后续很难 debug。

### `confidence` 参数是什么意思

`confidence` 表示 Agent 对当前判断的“把握程度”，通常用于描述模型对意图分类、路由选择、工具选择或答案判断的置信度。它一般不是严格数学意义上的真实概率，而是一个工程决策信号。

常见取值范围是 `0` 到 `1`：

- `0.9 - 1.0`: 非常确定，可以直接执行
- `0.7 - 0.9`: 比较确定，通常可以执行
- `0.5 - 0.7`: 不太确定，建议进入保守流程
- `< 0.5`: 很不确定，建议追问用户或交给人工处理

在 Routing 里，`confidence` 常用来决定是否自动执行：

```python
if decision["confidence"] < 0.65:
    route = "ask_clarification"
else:
    route = decision["intent"]
```

示例：

```json
{
  "intent": "ask_clarification",
  "confidence": 0.42,
  "reason": "用户只说“帮我处理一下”，目标不明确",
  "next_step": "询问用户希望处理代码、文档、邮件还是其他任务"
}
```

简单理解：`confidence` 是 Agent 的“自我确定程度”。它帮助系统决定是继续自动执行，还是先追问、降级、走默认流程或转人工。

## 5. Router 与 LLM Client 的连接

Router 应该依赖 LLM Client 的 JSON 能力，而不是自己手写模型请求。

```python
decision, response = client.chat_json(
    prompt=router_prompt,
    json_schema=ROUTING_SCHEMA,
)
```

这样 Router 自动获得：

- retry
- timeout
- request id
- token 统计
- JSON 解析失败异常
- 结构化日志

## 6. Routing 的工程注意事项

### 路由枚举要小

不要一开始设计 30 个 route。初学阶段建议从 4-6 个开始：

- `answer_question`
- `write_code`
- `search_docs`
- `use_tool`
- `ask_clarification`
- `handoff_human`

### 低置信度要有策略

例如：

```python
if decision["confidence"] < 0.65:
    route = "ask_clarification"
```

### 日志要记录决策

Router 日志至少记录：

- 用户请求摘要
- route
- confidence
- reason
- request_id

### 路由不是越智能越好

能用规则稳定解决的，就不要都交给模型。好的 Agent 往往是“规则负责确定性，模型负责语义弹性”。

## 7. 今日练习

基于本项目的 `examples/json_output_demo.py`，你可以继续扩展：

1. 新建 `router.py`
2. 定义 `RouteDecision` dataclass
3. 把 demo 里的 `ROUTING_SCHEMA` 移到 router 模块
4. 写一个 `route(user_input: str)` 方法
5. 对低置信度结果返回 `ask_clarification`

推荐的下一步产物：

```text
router.py
examples/routing_demo.py
docs/routing_design.md
```

当你完成这些，Agent 的“模型调用层”和“调度决策层”就分开了，后面接 Tool、Memory、Planner 都会更顺。
