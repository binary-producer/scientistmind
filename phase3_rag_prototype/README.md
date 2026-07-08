# ScientistMind-Agent 第三阶段：最小 RAG 原型

本阶段目标：把前两阶段的资料库和思维模式库连接起来，实现一个最小可验证流程。

```text
用户科研问题
-> 选择科学家思维模式
-> 检索相关案例/模式/物理诺奖资料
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
- `research_assistant.py`：模式选择 + 检索 + 上下文组装 + 初步回答。
- `evaluate_rag.py`：用典型科研问题检查模式选择和检索结果是否合理。
- `rag_eval_report.md`：评测报告。
- `rag_check_notes.md`：RAG 增强与检查记录。

## 本地运行

从本目录运行：

```powershell
python build_rag_corpus.py
```

从项目根目录运行：

```powershell
python phase3_rag_prototype\build_rag_corpus.py
```

检索：

```powershell
python phase3_rag_prototype\simple_retriever.py "battery cathode energy density material mechanism"
```

研究问题分析：

```powershell
python phase3_rag_prototype\research_assistant.py "How can we improve the lifetime of perovskite solar cells?"
```

检查 RAG 效果：

```powershell
python phase3_rag_prototype\evaluate_rag.py
```

## 新增样例查询

数据库扩展后，可以测试这些新方向：

```powershell
python phase3_rag_prototype\simple_retriever.py "artemisinin malaria traditional herb active compound"
python phase3_rag_prototype\simple_retriever.py "penicillin mold contamination bacterial inhibition"
python phase3_rag_prototype\simple_retriever.py "protein sequence fragments insulin"
python phase3_rag_prototype\simple_retriever.py "x-ray diffraction crystal structure Hodgkin"
```

## 当前设计取舍

为了保证本地可运行，这一版没有依赖 LangChain、FAISS 或 OpenAI API。它先用带查询扩展、标题加权、文档类型加权的本地 BM25 风格检索完成 MVP。

下一步可以把 `simple_retriever.py` 替换为：

- OpenAI embeddings
- FAISS 向量库
- LlamaIndex / LangChain retriever
- Streamlit 前端

## 数据库扩展后的同步

运行以下脚本会自动重建本阶段语料：

```powershell
python tools\expand_scientistmind_database.py
```

如果只手动修改了第一阶段或第二阶段 JSON，也可以单独运行：

```powershell
python phase3_rag_prototype\build_rag_corpus.py
```
