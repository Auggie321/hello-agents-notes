# Agent Loop

```mermaid
flowchart TD
  A[User input] --> B[Append user message to state]
  B --> C[llm_call messages + tools]
  C --> D{Response type}
  D -->|final| E[Return answer]
  D -->|tool_call| F[Validate tool name and args]
  F --> G[Execute application tool]
  G --> H[Append observation to state]
  H --> I{max_steps reached?}
  I -->|No| C
  I -->|Yes| J[Stop with fallback answer]
```

## 核心理解

Agent 的最小结构不是“一个模型”，而是：

```text
状态 + 模型调用 + 工具调用 + 循环控制 + 终止条件
```

LLM 负责提出下一步动作，应用代码负责验证动作、执行工具、记录观察结果，并决定是否继续循环。
