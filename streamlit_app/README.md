# ScientistMind-Agent Streamlit 展示界面

本目录提供一个用于暑研汇报的 Streamlit 展示界面。页面会读取项目内的 JSON 数据库和后端路由代码，因此数据库扩展后，案例数量、思维模式数量、RAG 检索结果和自动推荐结果都会随之变化。

## 当前展示数据

| 数据 | 当前数量 |
|---|---:|
| 科学家深度案例 | 12 |
| 科学家思维模式 | 15 |
| 物理诺奖扩展索引 | 60 |
| RAG 语料文档 | 87 |
| Persona 模式 | 6 |

## 功能

- 输入研究课题，自动判断课题性质。
- 自动选择合适的科学家 Persona 和思维模式。
- 展示 RAG 检索到的案例、模式和资料索引。
- 默认尝试使用 BM25 + 本地 CPU embedding 混合检索；如果 embedding 索引不存在，会自动回退到 BM25。
- 展示 Scientist Agent 的问题拆解、假设、实验、指标、风险和时间线。
- 对比不同科学家 Persona 下的研究方案差异。
- 展示四系统比较、分层评估、全面评估和鲁棒性评估结果。
- 浏览科学家 Persona 库、思维模式库、案例库和物理诺奖资料索引。

## 页面结构

- `项目总览`：展示暑研路线、核心指标和评估摘要。
- `自动路由`：展示课题性质检测、推荐 Persona 和推荐思维模式。
- `RAG 证据`：展示当前问题命中的案例、思维模式、上下文材料和检索模式。
- `研究方案`：展示 Scientist Agent 的完整研究计划。
- `科学家人格`：切换不同科学家模式，查看人格化假设和实验设计。
- `人格对比`：横向比较六种科学家思维方式。
- `资料进化`：联网搜索学术元数据，审核后加入本地 RAG 用户索引。
- `评估结果`：展示项目内置评估数据。
- `数据库浏览`：浏览科学家 Persona 库、思维模式库、案例库和物理诺奖资料索引。

## 推荐运行方式

在项目根目录运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1 -RunApp
```

如果已经安装过依赖，也可以直接运行：

```powershell
.\.venv\Scripts\python.exe streamlit_app\run_app.py
```

然后打开：

```text
http://localhost:8501
```

## 启用 embedding / hybrid 检索

如果页面显示 `bm25_fallback`，说明 embedding 索引还没有生成。先停止 Streamlit，然后在项目根目录运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1 -BuildEmbeddingIndex
```

或者直接运行：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\build_embedding_index.py
```

`资料进化` 页面可以联网搜索 OpenAlex / Semantic Scholar / Crossref / arXiv 元数据。搜索结果会进入候选队列，用户接受后才加入本地 RAG 用户索引。接受资料后请重建索引：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\build_embedding_index.py --include-user-index
```

构建成功后重新启动网站：

```powershell
.\.venv\Scripts\python.exe streamlit_app\run_app.py
```

不要直接使用系统 Python 运行索引脚本：

```powershell
python phase3_rag_prototype\build_embedding_index.py
```

因为系统 Python 可能没有安装项目依赖，会出现 `ModuleNotFoundError: No module named 'numpy'`。

## 手动安装依赖

通常不需要手动安装，优先使用 `setup_env.ps1`。如果确实需要手动安装，请使用项目虚拟环境：

```powershell
.\.venv\Scripts\python.exe -m pip install -r streamlit_app\requirements.txt
```

## 修改数据后的刷新方式

如果运行了数据库扩展脚本或手动修改了以下文件：

- `phase1_scientist_thinking/scientist_cases.json`
- `phase2_thinking_patterns/thinking_patterns.json`
- `phase2_thinking_patterns/pattern_selector_rules.json`
- `phase3_rag_prototype/rag_corpus.jsonl`
- `phase5_persona_agent/auto_router.py`

请重启 Streamlit。只刷新浏览器有时不够，因为页面中使用了 Streamlit 缓存。

## 数据库扩展

从项目根目录运行：

```powershell
.\.venv\Scripts\python.exe tools\expand_scientistmind_database.py
```

该脚本会追加或更新科学家案例、思维模式、选择规则、prompt 模板和 RAG 语料。脚本按 ID 更新，不会重复写入同一个样本。

## 展示建议

推荐现场输入以下课题：

- `How can we improve the lifetime of perovskite solar cells under heat and humidity?`
- `How can synthetic mRNA reduce immune inflammation while improving protein expression?`
- `How could programmable gene editing be achieved around 2010?`
- `如何从传统草药中分离治疗疟疾的活性成分？`
- `为什么污染的培养皿出现了抑菌圈？`
- `How can we infer a protein sequence from fragments?`
- `How can diffraction data reveal a complex molecule?`
