# ScientistMind-Agent Streamlit 展示界面

本目录提供一个用于暑研汇报的 Streamlit 展示界面。

## 功能

- 输入研究课题，自动判断课题性质。
- 自动选择合适的科学家思维方式。
- 展示 Scientist Agent 的问题拆解、假设、实验、指标、风险和时间线。
- 对比不同科学家人格下的研究方案差异。
- 展示四系统比较、分层评估、全面评估和鲁棒性评估结果。

## 页面结构

- `项目总览`：展示暑研路线、核心指标和评估摘要。
- `自动路由`：展示课题性质检测、推荐人格和推荐思维模式。
- `研究方案`：展示 Scientist Agent 的完整研究计划。
- `科学家人格`：切换不同科学家模式，查看人格化假设和实验设计。
- `人格对比`：横向比较六种科学家思维方式。
- `资料进化`：联网搜索学术元数据，审核后加入本地 RAG 用户索引。
- `评估结果`：展示项目内置评估数据。
- `数据库浏览`：浏览科学家人格库、思维模式库、案例库和物理诺奖资料索引。

## 运行方式

在项目根目录一键创建虚拟环境、安装依赖并启动：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1 -RunApp
```

如需启用本地 CPU embedding 混合检索，先构建索引：

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_env.ps1 -BuildEmbeddingIndex
```

`资料进化` 页面可以联网搜索 OpenAlex / Semantic Scholar / Crossref / arXiv 元数据。搜索结果会进入候选队列，用户接受后才加入本地 RAG 用户索引。

如果已经安装依赖，也可以在项目根目录或本目录中运行：

```powershell
python -m streamlit run streamlit_app/app.py
```

如果本机没有 Streamlit：

```powershell
python -m pip install --target streamlit_app/.vendor -r streamlit_app/requirements.txt
python streamlit_app/run_app.py
```

## 展示建议

推荐现场输入以下课题：

- `How can we improve the lifetime of perovskite solar cells under heat and humidity?`
- `How can synthetic mRNA reduce immune inflammation while improving protein expression?`
- `How could programmable gene editing be achieved around 2010?`
- `如何开发高选择性的 CO2 还原催化剂？`
- `如何设计更稳定的锂金属电池负极？`
