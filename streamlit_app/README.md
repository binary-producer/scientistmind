# ScientistMind-Agent Streamlit 展示界面

本目录提供一个用于暑研汇报的 Streamlit 展示界面。

## 功能

- 输入研究课题，自动判断课题性质。
- 自动选择合适的科学家思维方式。
- 展示 Scientist Agent 的问题拆解、假设、实验、指标、风险和时间线。
- 对比不同科学家人格下的研究方案差异。
- 展示四系统比较、分层评估、全面评估和鲁棒性评估结果。
- 默认尝试使用 BM25 + 本地 CPU embedding 混合检索；如果 embedding 索引不存在，会自动回退到 BM25。

## 页面结构

- `项目总览`：展示暑研路线、核心指标和评估摘要。
- `自动路由`：展示课题性质检测、推荐人格和推荐思维模式。
- `RAG 证据`：展示检索命中的思维模式、上下文和检索模式。
- `研究方案`：展示 Scientist Agent 的完整研究计划。
- `科学家人格`：切换不同科学家模式，查看人格化假设和实验设计。
- `人格对比`：横向比较六种科学家思维方式。
- `评估结果`：展示项目内置评估数据。
- `数据库浏览`：浏览科学家人格库、思维模式库、案例库和物理诺奖资料索引。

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

## 展示建议

推荐现场输入以下课题：

- `How can we improve the lifetime of perovskite solar cells under heat and humidity?`
- `How can synthetic mRNA reduce immune inflammation while improving protein expression?`
- `How could programmable gene editing be achieved around 2010?`
- `如何开发高选择性的 CO2 还原催化剂？`
- `如何设计更稳定的锂金属电池负极？`
