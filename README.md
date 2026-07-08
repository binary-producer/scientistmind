# ScientistMind-Agent

基于科学家思维模式与 RAG 的科研问题辅助系统。

本项目按暑研报告结构整理为 8 个部分：

| 部分 | 目录 | 内容 |
|---|---|---|
| 阶段 1 | `phase1_scientist_thinking` | 科学家案例分析与物理诺奖资料索引 |
| 阶段 2 | `phase2_thinking_patterns` | 科学思维模式库 |
| 阶段 3 | `phase3_rag_prototype` | 本地 RAG 检索原型 |
| 阶段 4 | `phase4_scientist_agent` | Scientist Agent |
| 阶段 5 | `phase5_persona_agent` | Persona Agent 与自动路由 |
| 阶段 6 | `phase6_evaluation` | 多层评估与修正 |
| 最终报告 | `final_report` | 暑研报告正文、提纲和产物清单 |
| 展示界面 | `streamlit_app` | Streamlit 可视化演示界面 |

## 项目目标

验证一个最小可行命题：

> 科学家的研究思维可以被结构化提取，并能够帮助大模型生成更高质量的研究假设和实验方案。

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

## 展示界面

如果已经安装 Streamlit：

```powershell
python -m streamlit run streamlit_app/app.py
```

如果没有安装 Streamlit：

```powershell
python -m pip install --target streamlit_app/.vendor -r streamlit_app/requirements.txt
python streamlit_app/run_app.py
```

## 报告材料

建议从以下文件开始：

- `final_report/summer_research_report.md`
- `final_report/report_outline.md`
- `final_report/project_artifacts.md`

## 当前内部评估摘要

| 评估 | 结果 |
|---|---:|
| 四系统比较：Baseline | 2.84 |
| 四系统比较：RAG | 3.38 |
| 四系统比较：Scientist Agent | 4.04 |
| 四系统比较：Persona Agent | 4.34 |
| Comprehensive Evaluation | 16/16 passed, average score 0.943 |
| Robustness Evaluation | 12/12 passed, average score 0.986 |
| Layered Evaluation Macro Overall | 4.48 |

说明：这些结果来自项目内置启发式评估集，后续正式暑研报告中应继续加入导师或研究生匿名评分。
