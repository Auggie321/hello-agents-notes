# AI Agent 半个月学习与开发计划

## 目标

在 15 天内，通过手写代码理解 AI Agent 的底层机制，并能阅读、改造和定制开源 Python Agent 项目。

这个计划不以“看完文档”为目标，而以“写出可运行 demo”为目标。每个重要术语都应该对应：

- 一段可运行代码
- 一个最小例子
- 一个失败案例
- 一个评估指标

重点覆盖内容：

- Agent Loop
- Routing
- Tool Calling
- ReAct
- Memory
- RAG
- Planning
- Reflection
- Multi-Agent
- Evaluation
- Tracing

---

## 每日时间安排建议

如果每天时间比较充裕，建议按 6-8 小时安排：

| 时间段 | 内容 |
| --- | --- |
| 1.5 小时 | 阅读文档或源码 |
| 2.5 小时 | 手写代码实现 |
| 1 小时 | 调试与记录失败案例 |
| 1 小时 | 整理术语、流程图和笔记 |
| 1-2 小时 | 扩展实验或阅读开源项目 |

每天结束时建议固定输出三样东西：

1. 今日代码 demo
2. 今日术语表
3. 今日踩坑记录

---

## 总体学习方法

建议不要一开始就直接重度依赖 LangChain、LangGraph、CrewAI 等框架。

更好的顺序是：

1. 先手写最小 Agent。
2. 再实现 Routing、Tool Calling、Memory、RAG 等核心模块。
3. 然后阅读轻量开源项目。
4. 最后再学习成熟框架如何工程化这些能力。

这样你在读源码时，不会只是看 API，而是能看懂框架为什么要这样设计。

---

# 第 1 阶段：Agent 基础与最小闭环

## Day 1：理解 AI Agent 的最小结构

### 学习目标

理解 Agent 的基本运行逻辑：

```text
输入 -> LLM 思考 -> 选择动作 -> 执行动作 -> 观察结果 -> 继续或结束
```

Agent 的本质可以先理解为：

```text
状态 + 模型调用 + 工具调用 + 循环控制 + 终止条件
```

### 关键词

- Agent
- LLM
- Message
- System Prompt
- Tool
- Observation
- Agent Loop
- State

### 实践任务

手写一个最小 Agent：

```text
user input
  -> llm_call()
  -> 判断是否需要工具
  -> 执行工具
  -> 返回结果
```

### 产出

- `01_minimal_agent/main.py`
- `glossary.md`
- 一张 Agent Loop 流程图

---

## Day 2：封装 LLM Client

### 学习目标

理解模型调用并不是简单调用一次 `chat()`，还涉及：

- prompt 管理
- message 历史
- JSON 输出
- retry
- timeout
- token 成本
- 错误处理
- 日志记录

### 实践任务

实现：

```text
llm_client.py
config.py
logger.py
```

支持：

- 普通文本输出
- JSON 格式输出
- 异常重试
- 请求日志
- 简单 token 和耗时统计

### 产出

- `llm_client.py`
- `examples/json_output_demo.py`
- 一份 LLM 调用流程笔记

---

# 第 2 阶段：重点学习 Routing

Routing 是 AI Agent 的关键能力之一。它负责根据用户输入、当前状态或模型判断，把任务交给不同工具、流程节点或子 Agent。

你可以把 Routing 理解成 Agent 系统里的“调度决策层”。

---

## Day 3：规则路由 Rule-Based Routing

### 学习目标

理解最简单的 Routing：根据关键词、正则表达式或固定规则判断用户意图。

### 关键词

- Routing
- Intent
- Rule Router
- Fallback
- Confidence

### 实践任务

写一个客服路由器：

```text
查订单 -> order_agent
退款 -> refund_agent
技术问题 -> tech_agent
其他 -> fallback_agent
```

准备至少 30 条测试输入。

### 产出

- `02_routing/rule_router.py`
- `02_routing/router_cases.json`
- 误判案例记录

---

## Day 4：LLM Routing

### 学习目标

用 LLM 判断用户请求应该交给哪个 Agent 或工具。

### 实践任务

实现：

```text
02_routing/llm_router.py
```

要求模型只输出结构化 JSON：

```json
{
  "intent": "refund",
  "confidence": 0.86,
  "reason": "用户提到退款和订单取消"
}
```

### 产出

- `02_routing/llm_router.py`
- Rule Router 与 LLM Router 准确率对比
- LLM Router 失败案例记录

---

## Day 5：Embedding Routing

### 学习目标

理解语义路由：不是靠关键词，而是靠向量相似度判断用户意图。

### 关键词

- Embedding
- Vector
- Similarity
- Semantic Routing
- Cosine Similarity

### 实践任务

实现：

```text
02_routing/embedding_router.py
```

为每个意图准备几条示例句子，用 embedding 找最相似的意图。

### 产出

- `02_routing/embedding_router.py`
- 规则路由、LLM 路由、Embedding 路由对比表

---

## Day 6：Routing 评估系统

### 学习目标

不要只看“能不能跑”，要学会评估 Agent 行为。

### 关键词

- Evaluation
- Accuracy
- Latency
- Cost
- Confusion Matrix
- Fallback Rate

### 实践任务

写一个评估脚本：

```text
02_routing/eval_router.py
```

统计：

- 总准确率
- 每类意图准确率
- 平均耗时
- 失败样例
- fallback 比例
- 不同 router 的成本差异

### 产出

- `02_routing/eval_router.py`
- `routing_report.md`

---

# 第 3 阶段：Tool Calling 与 ReAct

## Day 7：手写 Tool Calling

### 学习目标

理解工具调用的本质：

```text
模型决定调用哪个函数
程序执行函数
函数结果再喂回模型
```

### 关键词

- Tool Calling
- Function Schema
- Arguments
- Tool Result
- Validation

### 实践任务

实现三个工具：

```text
calculator
search_docs
read_file
```

每个工具都需要有：

- 名称
- 描述
- 参数 schema
- 参数校验
- 执行结果
- 错误处理

### 产出

- `03_tools/tools.py`
- `03_tools/tool_calling_demo.py`

---

## Day 8：实现 ReAct Agent

### 学习目标

理解 ReAct 模式：

```text
Thought -> Action -> Observation -> Thought -> Final Answer
```

### 实践任务

手写一个 ReAct Agent，可以多轮调用工具解决问题。

需要处理：

- 最大循环次数
- 工具不存在
- 工具参数错误
- 模型输出格式错误
- Agent 无法完成任务时的 fallback

### 产出

- `03_tools/react_agent.py`
- 至少 5 个复杂任务测试
- 循环失控、工具选错、幻觉等失败案例记录

---

# 第 4 阶段：Memory 与 RAG

## Day 9：短期记忆与状态管理

### 学习目标

理解 Agent 的 State 不只是聊天记录。

State 可能包含：

- 历史消息
- 当前任务
- 工具调用记录
- 中间推理结果
- 用户偏好
- 检索上下文
- 错误状态

### 关键词

- State
- Short-term Memory
- Conversation History
- Scratchpad
- Checkpoint

### 实践任务

给 Agent 增加：

- 历史消息
- 当前任务状态
- 工具调用记录
- 最大上下文控制

### 产出

- `04_memory/state.py`
- `04_memory/memory_agent.py`

---

## Day 10：RAG 入门

### 学习目标

让 Agent 能基于文档回答问题，而不是只依赖模型记忆。

### 关键词

- RAG
- Chunking
- Embedding
- Retriever
- Context Window
- Citation

### 实践任务

把正在学习的 Agent 文档切块，做一个简单文档问答 Agent。

基础流程：

```text
文档 -> chunk -> embedding -> vector store -> retrieve -> answer with context
```

### 产出

- `05_rag/ingest.py`
- `05_rag/retriever.py`
- `05_rag/rag_agent.py`
- 能回答 Routing 相关问题

---

# 第 5 阶段：Planning、Reflection 与 Multi-Agent

## Day 11：Planning Agent

### 学习目标

理解规划型 Agent 如何把复杂任务拆成步骤。

### 关键词

- Planning
- Task Decomposition
- Planner
- Executor
- Step

### 实践任务

实现：

```text
planner -> executor
```

输入一个复杂任务，让 Planner 先生成步骤，再由 Executor 执行。

### 产出

- `06_planning/planner_agent.py`
- `06_planning/executor_agent.py`

---

## Day 12：Reflection / Critic Agent

### 学习目标

理解反思机制：让一个 Agent 检查另一个 Agent 的输出。

### 关键词

- Reflection
- Critic
- Self-check
- Revision
- Feedback Loop

### 实践任务

实现：

```text
planner -> executor -> reviewer -> final
```

### 产出

- `06_planning/reflection_agent.py`
- reviewer 有效和无效的案例记录

---

## Day 13：Multi-Agent 协作

### 学习目标

理解多个 Agent 的协作模式。

### 关键词

- Multi-Agent
- Handoff
- Supervisor
- Worker Agent
- Debate
- Role-based Agent

### 实践任务

做一个学习助手系统：

```text
router_agent
  -> concept_teacher_agent
  -> code_teacher_agent
  -> quiz_agent
  -> reviewer_agent
```

### 产出

- `07_multi_agent/supervisor.py`
- `07_multi_agent/agents.py`

---

# 第 6 阶段：源码阅读与定制项目

## Day 14：阅读开源 Agent 项目

### 推荐阅读顺序

1. `agents-from-scratch`
2. `smolagents`
3. `openai-agents-python`
4. `langgraph`

### 阅读重点

不要一上来全读，重点看：

- Agent 类如何设计
- Tool 如何注册
- Runner 或 Executor 如何运行
- State 如何保存
- Routing 如何实现
- 错误如何处理
- tracing 和 logging 怎么做

### 产出

写一份源码阅读笔记：

```text
source_reading_notes.md
```

建议结构：

```markdown
# 项目名称

## 核心模块

## Agent 执行流程

## Tool 调用流程

## Routing 设计

## 值得借鉴的地方

## 我想改造的地方
```

---

## Day 15：完成自己的 Mini Agent 项目

### 项目建议

做一个“AI Agent 学习助手”。

功能包括：

- 输入一个术语，解释概念
- 给出代码示例
- 根据问题路由到不同 Agent
- 支持查询本地文档
- 支持工具调用
- 支持 quiz 测试
- 输出学习记录

### 最终目录建议

```text
agent-learning-lab/
  llm_client.py
  router.py
  tools.py
  react_agent.py
  memory.py
  rag.py
  planner.py
  agents/
    concept_agent.py
    code_agent.py
    quiz_agent.py
    reviewer_agent.py
  evals/
    test_cases.json
    eval_router.py
  docs/
    glossary.md
    learning_notes.md
```

### 最终产出

- 一个可运行的 AI Agent 学习助手
- 一份术语表
- 一份 Routing 实验报告
- 一份源码阅读笔记
- 一份失败案例总结

---

# 推荐开源项目

## 1. agents-from-scratch

适合最开始学习，代码结构更适合理解底层。

重点看：

- minimal agent
- routing
- tool calling
- memory
- planning
- evals

## 2. smolagents

适合学习轻量级 Agent 框架设计。

重点看：

- Agent 类
- Tool 类
- CodeAgent
- 执行循环

## 3. openai-agents-python

适合学习现代 Agent SDK 的工程结构。

重点看：

- Agent
- Runner
- tools
- handoffs
- guardrails
- tracing
- sessions

## 4. langgraph

适合学习状态图 Agent。

重点看：

- State
- Node
- Edge
- Conditional Edge
- Checkpoint
- Human-in-the-loop

---

# 术语学习模板

每个术语都按这个模板记录：

```markdown
## Routing

一句话解释：
根据输入、状态或模型判断，选择下一个工具、Agent 或流程节点。

代码位置：
`02_routing/llm_router.py`

最小例子：
用户说“我要退款”，路由到 `refund_agent`。

容易出错：
用户说“订单有问题”，可能不知道是查订单、退款还是投诉。

评估指标：
accuracy、latency、cost、fallback_rate。
```

建议重点整理这些术语：

```text
Agent
Agent Loop
Routing
Intent
Tool Calling
Function Schema
Observation
State
Memory
RAG
Chunking
Embedding
Retriever
Planner
Executor
Reflection
Multi-Agent
Handoff
Guardrails
Evaluation
Tracing
Checkpoint
Human-in-the-loop
```

---

# 失败案例记录模板

```markdown
## 失败案例标题

日期：

模块：

输入：

预期输出：

实际输出：

失败原因：

修复方案：

是否需要加入 eval：
是 / 否
```

建议重点记录：

- 路由错误
- 工具参数错误
- 模型输出格式错误
- 记忆污染
- RAG 检索不到
- 上下文太长
- Agent 循环失控
- 反思 Agent 乱改答案

---

# 最终验收标准

半个月结束时，建议至少留下这些成果：

```text
1. 一个可运行的 Mini Agent 项目
2. 一份完整术语表
3. 一份源码阅读笔记
4. 一份 Routing 实验报告
5. 一份失败案例总结
6. 一套基础 eval 测试集
```

如果能做到这些，说明你已经不是只在“看 Agent 文档”，而是在真正掌握 Agent 的运行机制和工程细节。
