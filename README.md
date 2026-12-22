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
├─ stanford-cs329z-notes/         # Stanford CS329Z 课程精要笔记（Lecture 1–6）
│  ├─ README.md                   # CS329Z 课程笔记目录索引
│  └─ lecture01–06-notes.html     # 各讲独立交互式 HTML 精要笔记
└─ README.md                      # 仓库总览（本文件）
```

## 学习模块导航

| 模块 | 来源 / 主题 | 内容形态 | 当前进度 | 入口 |
| --- | --- | --- | --- | --- |
| **Hello-Agents 教程笔记** | Datawhale《从零开始构建智能体》 | 章节习题答案、XMind 复习脑图、Python 代码实验 | 第一部分（1–3 章）、第二部分（4–7 章） | [hello-agents/README.md](./hello-agents/README.md) |
| **15 天手写 Agent 实战** | 零框架手写核心模块练习 | 计划表、流程图、术语表、可运行 Python Demo、测试集 | Day 1–3（Minimal Agent / LLM Client / Rule Router） | [ai-agent-15-day-learning-plan.md](./hello-agents/ai_practicePlan/ai-agent-15-day-learning-plan.md) |
| **Stanford CS329Z 笔记** | Stanford CS329Z: Engineering AI Agents | 独立交互式 HTML 精要笔记 | Lecture 1–6 | [stanford-cs329z-notes/README.md](./stanford-cs329z-notes/README.md) |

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

> 浏览 Stanford CS329Z 笔记：查看 [`stanford-cs329z-notes/README.md`](./stanford-cs329z-notes/README.md) 索引，或直接在浏览器中打开对应 `lectureXX-notes.html`。

## 后续规划与目录约定

- **持续扩充**：按课程 / 项目新增顶层专题目录（例如 `paper-notes/`、`mcp-practice/`、`langgraph-projects/` 等），每个专题目录内维护独立的 `README.md` 索引。
- **Hello-Agents 进阶**：继续补齐第三部分高级知识扩展章节，以及 `ai_practicePlan` Day 4–15 的代码与复盘记录。
- **CS329Z 跟进**：按 Lecture 持续补充后续课程笔记。
- **链接规范**：仓库内所有文档引用均使用相对路径，保证本地编辑器与 GitHub 均可直接跳转。

## 参考资源

- [Datawhale Hello-Agents 文档站](https://datawhalechina.github.io/hello-agents/#/)
- [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents)
