# Day 3：规则路由 Rule-Based Routing

## 学习目标

理解最简单、最可解释的 Agent Routing：根据关键词、正则表达式或固定业务规则判断用户意图，并把请求转给对应的专业 Agent。

本次产出：

- `02_routing/rule_router.py`：规则路由器功能代码
- `02_routing/router_cases.json`：36 条测试输入
- `02_routing/misclassification_log.md`：误判案例记录

## 核心关键词

### Routing

Routing 是“分流”。在 AI Agent 系统中，它通常位于用户输入之后、具体 Agent 或工具调用之前，负责判断下一步应该由谁处理。

典型链路：

```text
用户输入 -> Router -> order_agent / refund_agent / tech_agent / fallback_agent
```

在简单系统中，Router 可以是规则；在复杂系统中，Router 可以是分类模型、LLM、向量检索、工作流状态机，或几者组合。

### Intent

Intent 是“用户意图”，表示用户真正想完成的任务。例如：

- “帮我查订单” -> `order`
- “我要退款” -> `refund`
- “页面报错了” -> `technical_issue`

Intent 不等于关键词。关键词只是识别 intent 的线索。真实系统里，同一个 intent 会有很多表达方式。

### Rule Router

Rule Router 是规则路由器。它通过固定规则做判断，例如：

- 命中“订单 / 物流 / 快递” -> `order_agent`
- 命中“退款 / 退货 / 换货” -> `refund_agent`
- 命中“报错 / 登录不上 / 闪退” -> `tech_agent`
- 都没命中 -> `fallback_agent`

优点是简单、稳定、可解释、容易调试。缺点是召回能力弱，对歧义、多意图、口语化表达不够鲁棒。

### Fallback

Fallback 是兜底策略。当 Router 无法可靠判断用户意图时，不应该硬分配给某个 Agent，而应该进入 fallback。

常见 fallback 动作：

- 追问澄清：“你是想查询订单，还是申请退款？”
- 转人工
- 给出可选菜单
- 记录样本，后续补充规则或训练数据

### Confidence

Confidence 是置信度，表示系统对当前路由结果的把握程度。

在规则路由里，confidence 可以用非常简单的方式估算，例如：

- 命中一个普通关键词：中等置信度
- 命中多个关键词：更高置信度
- 命中强正则表达式：更高置信度
- 完全没命中：低置信度，走 fallback

不要把 confidence 当成绝对真理。它更适合作为“是否追问、是否转人工、是否记录复盘”的控制信号。

## 参考资料

1. [LangChain Multi-agent 文档：Router 模式](https://docs.langchain.com/oss/python/langchain/multi-agent)
   - 重点：Router 架构会先分类输入，再把请求交给专业 Agent。
   - 对本节启发：先不要急着做复杂 Agent，路由层本身就是一个独立模块。

2. [LangGraph Workflows and Agents：Routing](https://docs.langchain.com/oss/python/langgraph/workflows-agents)
   - 重点：Routing 可以作为工作流中的一个明确分支节点。
   - 对本节启发：规则路由可以从简单 if/else 开始，未来再迁移为图工作流节点。

3. [Dialogflow ES Intent Matching](https://docs.cloud.google.com/dialogflow/es/docs/intents-matching)
   - 重点：Intent matching 会给候选 intent 打分，低于阈值时进入 fallback。
   - 对本节启发：即使是规则系统，也应该保留 confidence 和 fallback 思维。

4. [Rasa Fallback and Human Handoff](https://legacy-docs-oss.rasa.com/docs/rasa/2.x/fallback-handoff/)
   - 重点：当分类置信度不足时，可以触发 fallback，并进一步澄清或转人工。
   - 对本节启发：fallback 不是失败，而是对不确定性的产品化处理。

## 实践任务设计

客服路由规则：

```text
查订单 -> order_agent
退款 -> refund_agent
技术问题 -> tech_agent
其他 -> fallback_agent
```

建议从 3 层规则开始：

1. 关键词：最快实现，例如“订单”“退款”“报错”。
2. 正则表达式：覆盖组合表达，例如“订单号 A12345”“退款多久到账”。
3. 优先级：解决关键词冲突，例如“取消订单并退款”优先进入售后退款。

## 代码结构

```text
02_routing/
  rule_router.py
  router_cases.json
  misclassification_log.md
```

## 运行方式

在 `day3` 目录下执行：

```powershell
python 02_routing/rule_router.py
```

或在仓库根目录执行：

```powershell
python .\hello-agents\ai_practicePlan\day3\02_routing\rule_router.py
```

如果 `router_cases.json` 存在，脚本会自动跑测试集并输出 JSON 报告。

## 学习重点

规则路由不是为了“聪明”，而是为了“确定”。它非常适合作为 Agent 系统的第一层防线：

- 高频、明确、稳定的需求用规则处理。
- 不明确的问题进入 fallback。
- 误判样本进入日志。
- 当规则越来越复杂时，再引入分类模型或 LLM Router。

## 进阶方向

- 增加 `human_handoff_agent` 处理“找人工”。
- 增加 `invoice_agent` 处理发票问题。
- 支持 multi-intent，把一句话拆成多个任务。
- 增加上下文状态，例如订单是否存在、是否已支付、是否已发货。
- 用 LLM 做二级路由：规则高置信度直接分流，低置信度交给 LLM 判断。
