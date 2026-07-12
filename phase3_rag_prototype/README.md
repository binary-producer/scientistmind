# ScientistMind-Agent 第三阶段：最小 RAG 原型

本阶段目标：把前两阶段的资料库和思维模式库连接起来，实现一个最小可验证流程。

```text
用户科研问题
-> 选择科学家思维模式
-> 检索相关案例 / 模式 / 物理诺奖资料
-> 组装上下文
-> 生成可交给 LLM 的提示词
-> 输出初步科研问题分析
```

## 当前语料规模

当前 RAG 语料包含 87 个文档：

| 文档类型 | 数量 |
|---|---:|
| 深度科学家案例 | 12 |
| 物理诺奖索引 | 60 |
| 思维模式 | 15 |

统计文件：`rag_corpus_stats.json`

## 文件说明

- `build_rag_corpus.py`：从第一阶段和第二阶段文件构建本地 RAG 语料。
- `rag_corpus.jsonl`：本地检索语料，每行一个文档。
- `rag_corpus.json`：同一语料的可读 JSON 版本。
- `rag_corpus_stats.json`：语料统计。
- `simple_retriever.py`：不依赖外部库的 BM25 风格检索器，包含中英文查询扩展。
- `build_embedding_index.py`：用本地 CPU embedding 模型构建向量索引。
- `vector_retriever.py`：基于本地向量索引做语义检索。
- `hybrid_retriever.py`：合并 BM25 与向量检索结果。
- `academic_search.py`：联网搜索学术元数据并写入候选队列。
- `academic_ingest.py`：把人工确认的候选资料加入本地用户索引。
- `academic_source_config.example.json`：可复制为本地配置的 API 来源示例。
- `research_assistant.py`：模式选择 + 检索 + 上下文组装 + 初步回答。
- `evaluate_rag.py`：用典型科研问题检查模式选择和检索结果是否合理。
- `rag_eval_report.md`：评测报告。
- `rag_check_notes.md`：RAG 增强与检查记录。

## 重要：使用项目虚拟环境

本项目依赖安装在 `.venv` 里。运行本阶段脚本时，推荐使用：

```powershell
.\.venv\Scripts\python.exe
```

不要直接使用系统 `python`，否则可能出现：

```text
ModuleNotFoundError: No module named 'numpy'
```

## 本地运行

以下命令都从项目根目录运行。

构建 RAG 语料：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\build_rag_corpus.py
```

BM25 检索：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\simple_retriever.py "battery cathode energy density material mechanism"
```

构建本地 CPU embedding 索引：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\build_embedding_index.py
```

如果已经接受了联网搜索到的学术资料，并希望它们参与向量检索：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\build_embedding_index.py --include-user-index
```

混合检索：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\hybrid_retriever.py "如何开发高选择性的 CO2 还原催化剂？"
```

联网搜索学术元数据并加入候选队列：

```text
python academic_search.py "perovskite solar cell humidity lifetime"
```

人工接受候选资料后加入本地用户索引：

```text
python academic_ingest.py --accept <candidate_id>
python build_embedding_index.py --include-user-index
```

研究问题分析：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\research_assistant.py "How can we improve the lifetime of perovskite solar cells?"
```

检查 RAG 效果：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\evaluate_rag.py
```

## 新增样例查询

数据库扩展后，可以测试这些新方向：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\simple_retriever.py "artemisinin malaria traditional herb active compound"
.\.venv\Scripts\python.exe phase3_rag_prototype\simple_retriever.py "penicillin mold contamination bacterial inhibition"
.\.venv\Scripts\python.exe phase3_rag_prototype\simple_retriever.py "protein sequence fragments insulin"
.\.venv\Scripts\python.exe phase3_rag_prototype\simple_retriever.py "x-ray diffraction crystal structure Hodgkin"
```

## embedding 索引说明

`build_embedding_index.py` 会生成：

```text
phase3_rag_prototype\embedding_index.npz
phase3_rag_prototype\embedding_index_meta.json
```

如果这两个文件不存在，`hybrid_retriever.py` 和网页会自动回退到 BM25，并显示 `bm25_fallback`。这不是代码错误，只是 embedding 索引还没有构建。

## 当前设计取舍

为了保证本地可运行，这一版不依赖 LangChain、FAISS 或 OpenAI API。它保留带查询扩展、标题加权、文档类型加权的本地 BM25 检索，并可选使用 FastEmbed + ONNX CPU 模型进行本地向量检索。

联网资料补充是半自动流程：搜索结果先进入 `pending_academic_sources.jsonl`，必须人工接受后才会进入 `accepted_academic_sources.jsonl` 并参与 RAG。两个文件和 `academic_source_config.local.json` 都是本地用户数据，不提交到 Git。

当前自动评测结果：7 个测试问题全部通过。详见 `rag_check_notes.md` 和 `rag_eval_report.md`。

下一步可以把本地检索替换或扩展为：

- OpenAI embeddings
- FAISS 向量库
- LlamaIndex / LangChain retriever
- Streamlit 前端

## 数据库扩展后的同步

运行以下脚本会自动重建本阶段语料：

```powershell
.\.venv\Scripts\python.exe tools\expand_scientistmind_database.py
```

如果只手动修改了第一阶段或第二阶段 JSON，也可以单独运行：

```powershell
.\.venv\Scripts\python.exe phase3_rag_prototype\build_rag_corpus.py
```
