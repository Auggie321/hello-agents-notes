# AI Agent 中 Temperature 参数笔记

## 1. Temperature 是什么

`temperature` 控制模型输出的随机性和发散程度。

它不是“智能程度”，也不是“准确率开关”，而是影响模型在多个可能答案之间如何选择。

直观理解：

| temperature | 输出特点 |
|---:|---|
| `0` | 非常稳定，倾向选择最确定的答案 |
| `0.2` | 较稳定，有少量表达弹性 |
| `0.7` | 更开放，回答更丰富、更有变化 |
| `1.0+` | 随机性明显增强，更有创意，但也更容易跑偏 |

## 2. 在 Agent 中为什么重要

AI Agent 通常不是一次性问答，而是由多个节点组成：

```text
用户输入
  -> Router
  -> Planner
  -> Tool Executor
  -> Summarizer
  -> Final Answer
```

不同节点对稳定性和创造性的要求不同，所以不应该整个 Agent 只使用一个固定 temperature。

核心原则：

> 决策类、结构化类、工具类任务用低 temperature；创意类、发散类任务可以用高 temperature。

## 3. 常见场景推荐值

| 场景 | 推荐 temperature | 原因 |
|---|---:|---|
| Routing 路由判断 | `0 ~ 0.2` | 需要稳定、可复现，避免同一句话每次路由不同 |
| JSON 结构化输出 | `0 ~ 0.2` | 降低格式错误和字段漂移 |
| Tool Calling 工具选择 | `0 ~ 0.2` | 工具调用要确定，不能随意发挥 |
| 代码生成 | `0.1 ~ 0.4` | 需要准确性，同时保留少量实现弹性 |
| 文档总结 | `0.2 ~ 0.5` | 既要忠实原文，也要表达自然 |
| 头脑风暴 | `0.7 ~ 1.0` | 需要更多候选想法 |
| 创意写作 | `0.8 ~ 1.2` | 允许更高变化和风格探索 |

## 4. 为什么 Routing 要低 Temperature

Routing 是 Agent 的调度决策层，它负责判断用户请求应该交给哪个流程、工具或子 Agent。

例如 Router 可能输出：

```json
{
  "route": "write_code",
  "confidence": 0.92,
  "reason": "用户明确要求生成代码文件"
}
```

如果 temperature 太高，同一个用户输入可能这次路由到 `write_code`，下次路由到 `search_docs`。这样 Agent 行为会变得不可预测。

因此，以下环节通常应该使用低 temperature：

- Routing
- JSON 输出
- Tool Calling
- 权限判断
- 状态判断
- 流程控制

## 5. 为什么创意任务可以高 Temperature

如果用户的目标是探索更多可能性，例如：

```text
帮我想 10 个 AI Agent 产品方向
```

这时高一点的 temperature 可以让模型产生更多不同角度的想法。

如果 temperature 太低，模型可能会输出比较常规、重复、保守的答案。

适合高 temperature 的任务：

- 产品创意
- 命名
- 头脑风暴
- 文案变体
- 故事创作
- 多方案探索

## 6. 推荐工程配置

可以在 `config.py` 中定义不同场景的 temperature 预设：

```python
DEFAULT_TEMPERATURE = 0.2

TEMPERATURE_PRESETS = {
    "deterministic": 0.0,
    "structured": 0.1,
    "coding": 0.2,
    "balanced": 0.5,
    "creative": 0.8,
}
```

调用时根据任务类型选择：

```python
client.chat_json(
    prompt=router_prompt,
    temperature=TEMPERATURE_PRESETS["structured"],
)

client.chat_text(
    prompt=brainstorm_prompt,
    temperature=TEMPERATURE_PRESETS["creative"],
)
```

## 7. Agent 节点配置示例

```python
AGENT_TEMPERATURES = {
    "router": 0.0,
    "planner": 0.2,
    "tool_selector": 0.0,
    "json_output": 0.1,
    "code_writer": 0.2,
    "summarizer": 0.3,
    "final_answer": 0.4,
    "brainstorm": 0.8,
}
```

这种设计比全局固定一个 temperature 更适合真实 Agent 系统。

## 8. 实战建议

初学 AI Agent 时，可以采用下面的默认策略：

| 模块 | 建议值 |
|---|---:|
| Router | `0` |
| JSON 输出 | `0.1` |
| Tool Calling | `0` |
| 代码生成 | `0.2` |
| 总结输出 | `0.3` |
| 普通对话 | `0.4 ~ 0.6` |
| 创意生成 | `0.8` |

对于大多数 Agent 核心流程，`0 ~ 0.3` 是更稳的默认区间。

## 9. 一句话总结

在 AI Agent 中，`temperature` 应该按节点配置：

> 需要稳定决策的地方用低温，需要发散创意的地方用高温。

不要把 temperature 理解成“越高越聪明”。真实工程里，稳定性往往比随机性更重要。
