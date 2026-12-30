# AI Agents 学习笔记仓库

本仓库用于系统化沉淀各类 **AI Agents** 课程、开源教程、论文精读与动手实战代码，按课程 / 专题分目录组织，持续更新。

## 目录结构

```text
hello-agents-notes/
├─ hello-agents/                  # Datawhale《Hello-Agents》笔记 + 15 天手写实战
│  ├─ README.md                   # 目录总索引与运行说明
│  ├─ 第一部分/                   # 第 1–3 章：智能体基础、发展史、LLM 基础
│  ├─ 第二部分/                   # 第 4–7 章：经典范式、低代码平台、框架实践与自建框架
│  └─ ai_practicePlan/            # 15 天手写 Agent 实战计划（Day 1–3 已完成）
├─ stanford-cs329z-notes/         # Stanford CS329Z 课程精要笔记（Lecture 1–11 + Guest Lecture）
│  ├─ lecture01-notes.html        # Lecture 1：AI Agents 导论与全景
│  ├─ lecture02-notes.html        # Lecture 2：LLMs for Agent Builders & Context Engineering
│  ├─ lecture03-notes.html        # Lecture 3：RAG 核心精要（BM25 到 Agentic RAG）
│  ├─ lecture04-notes.html        # Lecture 4：工具调用（Function Calling 与 MCP）
│  ├─ lecture05-notes.html        # Lecture 5：框架与编排（DSPy、LangGraph、Harness 与 Temporal）
│  ├─ lecture06-notes.html        # Lecture 6：设计模式与脚手架（ReAct、CodeAct、上下文工程与 Pi）
│  ├─ lecture07-notes.html        # Lecture 7：记忆架构（记忆类型、MemGPT、巩固维护与评测挑战）
│  ├─ lecture08-notes.html        # Lecture 8：多智能体系统（何时有益、编排通信协调与失败模式）
│  ├─ lecture09-notes.html        # Lecture 9：优化 Agent（提示词优化 GEPA/MIPROv2 vs. 权重优化 GRPO/在线蒸馏）
│  ├─ lecture10-notes.html        # Lecture 10：AI Agent 需要什么数据（轨迹/环境、五大造数路线与四大陷阱）
│  ├─ lecture11-notes.html        # Lecture 11：数据筛选与质量（Valid/Learnable/轨迹精选与 More vs. Better）
│  └─ guest-lecture-terminal-bench-notes.html  # Guest Lecture：Terminal-Bench: Evaluating AI Agents（Alex Shaw & Ryan Marten）
└─ README.md                      # 仓库总览（本文件）
```

## 学习模块导航

| 模块 | 来源 / 主题 | 内容形态 | 当前进度 | 入口 |
| --- | --- | --- | --- | --- |
| **Hello-Agents 教程笔记** | Datawhale《从零开始构建智能体》 | 章节习题答案、XMind 复习脑图、Python 代码实验 | 第一部分（1–3 章）、第二部分（4–7 章） | [hello-agents/README.md](./hello-agents/README.md) |
| **15 天手写 Agent 实战** | 零框架手写核心模块练习 | 计划表、流程图、术语表、可运行 Python Demo、测试集 | Day 1–3（Minimal Agent / LLM Client / Rule Router） | [ai-agent-15-day-learning-plan.md](./hello-agents/ai_practicePlan/ai-agent-15-day-learning-plan.md) |
| **Stanford CS329Z 笔记** | Stanford CS329Z: Engineering AI Agents | 独立交互式 HTML 精要笔记 | Lecture 1–11 + Guest Lecture | [stanford-cs329z-notes/](./stanford-cs329z-notes/) |

## Stanford CS329Z 课程笔记目录

| 讲次 | 主题 | 核心关键词 | 笔记入口 |
| --- | --- | --- | --- |
| **Lecture 1** | AI Agents 导论与全景 | Agent 定义、能力演进、工程化视角与课程框架 | [lecture01-notes.html](./stanford-cs329z-notes/lecture01-notes.html) |
| **Lecture 2** | LLMs for Agent Builders & Context Engineering | 模型能力边界、Prompt / 上下文工程基础、长上下文退化 | [lecture02-notes.html](./stanford-cs329z-notes/lecture02-notes.html) |
| **Lecture 3** | RAG 核心精要：从 BM25 到 Agentic RAG | 稀疏/稠密检索、Hybrid Search、Rerank 与 Agentic RAG | [lecture03-notes.html](./stanford-cs329z-notes/lecture03-notes.html) |
| **Lecture 4** | AI Agent 工具调用：Function Calling 与 MCP | 工具抽象、Structured Outputs、Function Calling 与 MCP 协议 | [lecture04-notes.html](./stanford-cs329z-notes/lecture04-notes.html) |
| **Lecture 5** | AI Agent 框架与编排 | 工程三支柱、DSPy（GEPA/RLM）、LangGraph、Agent Harness（HarnessTax）与 Temporal | [lecture05-notes.html](./stanford-cs329z-notes/lecture05-notes.html) |
| **Lecture 6** | AI Agent 设计模式与脚手架 | Workflow 五大原语（STORM/Archon）、ReAct/Reflexion/CodeAct/ReWOO & LLMCompiler、上下文工程（Batch Observation Masking/Skills）、Pi 案例 | [lecture06-notes.html](./stanford-cs329z-notes/lecture06-notes.html) |
| **Lecture 7** | AI Agent 记忆架构 | CoALA 四类记忆、三大存储（文件/库/图谱）、四大架构（Voyager/AWM、MemGPT、Generative Agents、Sleep-Time/A-MEM/Mem0）、四大评测与三大开放难题 | [lecture07-notes.html](./stanford-cs329z-notes/lecture07-notes.html) |
| **Lecture 8** | 多智能体系统（MAS） | SAS vs. MAS 决策准则、四大编排拓扑（DyLAN）、通信（Handoff/Agent-as-Tool/A2A）、协调基建（Task Ledger/G-Memory/Worktree）、MAST & CooperBench 失败模式、Anthropic C 编译器 Swarm | [lecture08-notes.html](./stanford-cs329z-notes/lecture08-notes.html) |
| **Lecture 9** | 优化 AI Agent：提示词 vs. 权重 | 最后一公里适配、Few-shot 自举、OPRO/MIPROv2/TextGrad/GEPA、SFT/PPO vs. GRPO/在线蒸馏、DGM & Auto-Research、BetterTogether 策略选型 | [lecture09-notes.html](./stanford-cs329z-notes/lecture09-notes.html) |
| **Guest Lecture** | Terminal-Bench: Evaluating AI Agents（Alex Shaw &amp; Ryan Marten） | Evals 即真相、Terminal-Bench（bash 统御一切）与 Harbor 框架、任务/环境/验证器编写法则、隔离防 Reward Hacking、6 步 QA 与 `rerun/regrade/reuse` 版本治理 | [guest-lecture-terminal-bench-notes.html](./stanford-cs329z-notes/guest-lecture-terminal-bench-notes.html) |
| **Lecture 10** | What Data Do AI Agents Need?（John Yang） | 教科书 vs. 湿实验室、轨迹（SFT）与环境（RL）、五大造数路线（Mind2Web/SWE-rebench/AgentTrek/Synatra/OS-Genesis/SWE-smith/DreamGym）、四大训练陷阱（Reward Hacking/背题污染/脚手架过拟合/倒 U 模式坍缩） | [lecture10-notes.html](./stanford-cs329z-notes/lecture10-notes.html) |
| **Lecture 11** | Better Data for AI Agents: Data Selection & Quality（John Yang） | 三层筛选漏斗（Valid/Learnable/优质轨迹）、SWE-bench Verified/APIGen/CodeMidas、RL 甜点区（1–7/8）与动态课程（DAPO/LEGO-RL/WebRL）、Qwen 验证监控/SWE-Prime 步骤级 Mask/EEF 回收负轨迹、LIMI 专才 vs. 保质规模化 | [lecture11-notes.html](./stanford-cs329z-notes/lecture11-notes.html) |

## 快速运行代码示例

在仓库根目录执行（PowerShell）：

```powershell
# Hello-Agents 第四章：计算器工具与失败处理示例
python .\hello-agents\第二部分\第四章\code\calculator_tool.py

# 15 天实战 Day 2：LLM Client 结构化 JSON 输出（mock 模式，无需 API Key）
python .\hello-agents\ai_practicePlan\day2\examples\json_output_demo.py --mock

# 15 天实战 Day 3：规则路由与 36 条测试集评估
python .\hello-agents\ai_practicePlan\day3\02_routing\rule_router.py
```

> 浏览 Stanford CS329Z 笔记：直接在浏览器中打开 [`stanford-cs329z-notes/`](./stanford-cs329z-notes/) 下的 `lecture01-notes.html` 至 `lecture11-notes.html` 及嘉宾串讲 `guest-lecture-terminal-bench-notes.html`。

## 后续规划与目录约定

- **持续扩充**：按课程 / 项目新增顶层专题目录（例如 `paper-notes/`、`mcp-practice/`、`langgraph-projects/` 等），每个专题目录内维护独立的 `README.md` 索引。
- **Hello-Agents 进阶**：继续补齐第三部分高级知识扩展章节，以及 `ai_practicePlan` Day 4–15 的代码与复盘记录。
- **CS329Z 跟进**：按 Lecture 持续补充后续课程笔记。
- **链接规范**：仓库内所有文档引用均使用相对路径，保证本地编辑器与 GitHub 均可直接跳转。

## 参考资源

- [Datawhale Hello-Agents 文档站](https://datawhalechina.github.io/hello-agents/#/)
- [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents)
- [Stanford CS329Z: Engineering AI Agents](https://cs329z.stanford.edu/)
