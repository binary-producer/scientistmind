# ScientistMind-Agent

伟大的 scientistmind 项目。

ScientistMind-Agent 是一个基于科学家思维模式与 RAG 的科研问题辅助系统。它把科学家案例、思维模板、RAG 检索、Agent 研究规划、科学家人格切换和多层评估整合成一个可运行的暑研项目原型。

## 项目目标

验证一个最小可行命题：

> 科学家的研究思维可以被结构化提取，并能够帮助大模型生成更高质量的研究假设和实验方案。

## 项目结构

| 部分 | 目录 | 内容 |
|---|---|---|
| 阶段 1 | `phase1_scientist_thinking` | 科学家案例分析与物理诺奖资料索引 |
| 阶段 2 | `phase2_thinking_patterns` | 科学思维模式库 |
| 阶段 3 | `phase3_rag_prototype` | 本地 RAG 检索原型 |
| 阶段 4 | `phase4_scientist_agent` | Scientist Agent |
| 阶段 5 | `phase5_persona_agent` | Persona Agent 与自动路由 |
| 阶段 6 | `phase6_evaluation` | 多层评估与修正 |
| Skill | `skill/scientistmind` | Codex/Agent 可复用 skill 描述 |
| 展示界面 | `streamlit_app` | Streamlit 可视化演示界面 |
| 最终报告 | `final_report` | 暑研报告正文、提纲和产物清单 |

## 核心流程

```text
科学家案例分析
↓
思维模式抽取
↓
RAG 检索
↓
Scientist Agent
↓
Persona Agent 与自动路由
↓
多层评估与修正
```

## Streamlit 展示界面

一键创建虚拟环境并安装依赖：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1
```

安装后直接启动展示界面：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1 -RunApp
```

如果要启用本地 CPU embedding 混合检索，先构建向量索引：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1 -BuildEmbeddingIndex
```

如需联网补充学术资料，可在 Streamlit 的 `资料进化` 页面搜索候选论文，人工接受后再重建索引。

如需手动安装依赖：

```powershell
python -m pip install -r streamlit_app/requirements.txt
```

运行：

```powershell
python streamlit_app/run_app.py
```

然后打开：

```text
http://localhost:8501
```

## 主要功能

- 输入研究课题，自动判断问题性质。
- 自动选择合适的科学家人格和思维模式。
- 检索 RAG 证据链。
- 生成问题拆解、研究假设、实验路线、评价指标、风险和时间线。
- 对比 Feynman、Goodenough、Doudna、Karikó、Curie、Einstein 等科学家人格。
- 展示四系统比较、历史发现回放、假设生成、研究规划和鲁棒性评估。

## 当前内部评估摘要

| 评估 | 结果 |
|---|---:|
| Baseline | 2.84 |
| RAG | 3.38 |
| Scientist Agent | 4.04 |
| Persona Agent | 4.34 |
| Comprehensive Evaluation | 16/16 passed, average score 0.943 |
| Robustness Evaluation | 12/12 passed, average score 0.986 |
| Layered Evaluation Macro Overall | 4.48 |

说明：这些结果来自项目内置启发式评估集。正式研究报告中仍应加入导师或研究生匿名评分。

## 重要说明

ScientistMind-Agent 是科研规划辅助系统，不是自动科学发现系统。它生成的假设和实验方案应由领域专家审核后再用于真实研究。
