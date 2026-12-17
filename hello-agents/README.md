# Hello-Agents 学习笔记与实战

本目录整理自 Datawhale 开源教程 [Hello-Agents：《从零开始构建智能体》](https://datawhalechina.github.io/hello-agents/#/) 的章节习题答案、复习脑图、代码实验，以及配套的 **15 天手写 AI Agent 实战计划**（`ai_practicePlan/`）。

## 目录结构

```text
hello-agents/
├─ 第一部分/                       # 基础理论（第 1–3 章）
│  ├─ 第一章/                      # 初识智能体（脑图 + 习题答案）
│  ├─ 第二章/                      # 智能体发展史（脑图 + 习题答案）
│  └─ 第三章/                      # 大语言模型基础（脑图 + 习题答案）
├─ 第二部分/                       # 范式、平台与框架（第 4–7 章）
│  ├─ 第四章/                      # 智能体经典范式构建（脑图 + 习题答案 + code/）
│  ├─ 第五章/                      # 基于低代码平台的智能体搭建（脑图 + 习题答案）
│  ├─ 第六章/                      # 框架开发实践（脑图 + 习题答案）
│  └─ 第七章/                      # 构建你的智能体框架（脑图 + 习题答案）
├─ ai_practicePlan/               # 15 天手写 AI Agent 实战计划（Day 1–3 已落地）
│  ├─ ai-agent-15-day-learning-plan.md
│  ├─ day1/                        # 最小 Agent Loop + 术语表 + main.py
│  ├─ day2/                        # 工程化 LLM Client + JSON 输出 + 日志与文档
│  └─ day3/                        # 规则路由 Rule-Based Routing + 测试集 + 误判日志
└─ README.md
```

## 教程章节索引

| 部分 | 章节 | 主题 | 习题答案 | 复习脑图 | 配套代码 |
| --- | --- | --- | --- | --- | --- |
| 第一部分 | 第一章 | 初识智能体 | [习题答案](./第一部分/第一章/第一章-初识智能体-习题答案.md) | [XMind](./第一部分/第一章/hello_agents_chapter1_mindmap.xmind) | - |
| 第一部分 | 第二章 | 智能体发展史 | [习题答案](./第一部分/第二章/第二章-智能体发展史-习题答案.md) | [XMind](./第一部分/第二章/第二章-智能体发展史-复习脑图.xmind) | - |
| 第一部分 | 第三章 | 大语言模型基础 | [习题答案](./第一部分/第三章/第三章-大语言模型基础-习题答案.md) | [XMind](./第一部分/第三章/第三章_大语言模型基础_复习脑图.xmind) | - |
| 第二部分 | 第四章 | 智能体经典范式构建 | [习题答案](./第二部分/第四章/第四章-智能体经典范式构建-习题答案.md) | [XMind](./第二部分/第四章/第四章-智能体经典范式构建-复习脑图.xmind) | [code/](./第二部分/第四章/code/) |
| 第二部分 | 第五章 | 基于低代码平台的智能体搭建 | [习题答案](./第二部分/第五章/第五章%20基于低代码平台的智能体搭建-习题答案.md) | [XMind](./第二部分/第五章/chapter5-low-code-agents-review.xmind) | - |
| 第二部分 | 第六章 | 框架开发实践 | [习题答案](./第二部分/第六章/第六章习题答案.md) | [XMind](./第二部分/第六章/第六章框架开发实践脑图.xmind) | - |
| 第二部分 | 第七章 | 构建你的智能体框架 | [习题答案](./第二部分/第七章/第七章-构建你的智能体框架-习题答案.md) | [XMind](./第二部分/第七章/第七章-构建你的智能体框架-复习脑图.xmind) | - |

### 第四章代码实验

`第二部分/第四章/code/` 包含 3 个轻量 Python 示例：

- [`calculator_tool.py`](./第二部分/第四章/code/calculator_tool.py)：安全计算器工具封装与工具选择失败处理
- [`dynamic_planner.py`](./第二部分/第四章/code/dynamic_planner.py)：动态重规划与分层规划示例
- [`react_structured_parser.py`](./第二部分/第四章/code/react_structured_parser.py)：ReAct 结构化 JSON 输出解析

## 15 天手写实战计划（`ai_practicePlan/`）

总计划文档：[AI Agent 半个月学习与开发计划](./ai_practicePlan/ai-agent-15-day-learning-plan.md)

| 进度 | 主题 | 核心文档 | 代码与产物 |
| --- | --- | --- | --- |
| Day 1 | 最小 Agent Loop | [agent_loop.md](./ai_practicePlan/day1/agent_loop.md)、[glossary.md](./ai_practicePlan/day1/glossary.md) | [`01_minimal_agent/main.py`](./ai_practicePlan/day1/01_minimal_agent/main.py) |
| Day 2 | 工程化 LLM Client | [day2/README.md](./ai_practicePlan/day2/README.md)、[docs/](./ai_practicePlan/day2/docs/) | [`llm_client.py`](./ai_practicePlan/day2/llm_client.py)、[`json_output_demo.py`](./ai_practicePlan/day2/examples/json_output_demo.py) |
| Day 3 | 规则路由 Routing | [Day3_Rule_Based_Routing.md](./ai_practicePlan/day3/Day3_Rule_Based_Routing.md)、[misclassification_log.md](./ai_practicePlan/day3/02_routing/misclassification_log.md) | [`rule_router.py`](./ai_practicePlan/day3/02_routing/rule_router.py)、[`router_cases.json`](./ai_practicePlan/day3/02_routing/router_cases.json) |

## 快速运行示例

在 `hello-agents/` 目录下运行（PowerShell）：

```powershell
# 第四章：计算器工具示例
python .\第二部分\第四章\code\calculator_tool.py

# Day 2：LLM Client JSON 输出 mock 演示（无需 API Key）
python .\ai_practicePlan\day2\examples\json_output_demo.py --mock

# Day 3：规则路由测试集评估
python .\ai_practicePlan\day3\02_routing\rule_router.py
```

## 参考链接

- [Hello-Agents 官方文档站](https://datawhalechina.github.io/hello-agents/#/)
- [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents)
- [Hello-Agents Releases](https://github.com/datawhalechina/hello-agents/releases/latest/)
