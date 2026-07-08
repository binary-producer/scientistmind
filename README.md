# ScientistMind-Agent

欢迎来到我们伟大的scientiestmind暑研伟大工程 ！☆*: .｡. o(≧▽≦)o .｡.:*☆！

ScientistMind-Agent 是一个基于科学家思维模式与 RAG 的科研问题辅助系统。它把科学家案例、思维模板、本地 RAG 检索、Agent 研究规划、科学家人格切换和多层评估整合成一个可运行的暑研项目原型。

## 项目目标

验证一个最小可行命题：

> 科学家的研究思维可以被结构化提取，并能够帮助模型生成更高质量的研究假设和实验方案。

## 项目结构

| 部分 | 目录 | 内容 |
|---|---|---|
| 阶段 1 | `phase1_scientist_thinking` | 科学家案例分析与物理诺奖资料索引 |
| 阶段 2 | `phase2_thinking_patterns` | 科学思维模式库 |
| 阶段 3 | `phase3_rag_prototype` | 本地 RAG / BM25 / CPU embedding 混合检索 |
| 阶段 4 | `phase4_scientist_agent` | Scientist Agent |
| 阶段 5 | `phase5_persona_agent` | Persona Agent 与自动路由 |
| 阶段 6 | `phase6_evaluation` | 多层评估与修正 |
| Skill | `skill/scientistmind` | Codex/Agent 可复用 skill 描述 |
| 展示界面 | `streamlit_app` | Streamlit 可视化演示界面 |
| 最终报告 | `final_report` | 暑研报告正文、提纲和产物清单 |

## 第一次运行

在项目根目录运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1
```

这一步会创建 `.venv` 虚拟环境，并用项目自己的 Python 安装依赖。

## 构建 embedding 索引

如果要启用本地 CPU embedding / hybrid 检索，先运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1 -BuildEmbeddingIndex
```

也可以直接用虚拟环境里的 Python：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\build_embedding_index.py
```

不要直接运行 `python phase3_rag_prototype\build_embedding_index.py`，因为系统 Python 可能没有 `numpy`、`fastembed` 等项目依赖。

构建成功后会生成：

```text
phase3_rag_prototype\embedding_index.npz
phase3_rag_prototype\embedding_index_meta.json
```

如果没有这两个文件，网站仍然可以运行，但检索模式会显示 `bm25_fallback`，意思是自动退回普通 BM25 检索。

## 启动网页

推荐：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1 -RunApp
```

如果依赖已经装好，也可以直接运行：

```powershell
.\.venv\Scripts\python.exe streamlit_app\run_app.py
```

然后打开：

```text
http://localhost:8501
```

## 常见运行顺序

完整流程：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1 -BuildEmbeddingIndex
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1 -RunApp
```

依赖已经装过时：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\build_embedding_index.py
.\.venv\Scripts\python.exe streamlit_app\run_app.py
```

## 主要功能

- 输入研究课题，自动判断问题性质。
- 自动选择合适的科学家人格和思维模式。
- 检索 RAG 证据链。
- 生成问题拆解、研究假设、实验路线、评价指标、风险和时间线。
- 对比 Feynman、Goodenough、Doudna、Kariko、Curie、Einstein 等科学家人格。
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
