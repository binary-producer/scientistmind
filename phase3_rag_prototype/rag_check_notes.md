# RAG 增强与检查记录

## 本次增强

1. 查询扩展  
   对常见科研词加入同义词和相关词扩展。例如：

   - `battery` -> `cathode`, `electrode`, `lithium`, `energy density`
   - `perovskite` -> `solar`, `photovoltaic`, `stability`, `degradation`
   - `mRNA` -> `RNA`, `nucleoside`, `inflammation`, `protein`
   - `detector` -> `measurement`, `instrument`, `sensitivity`, `signal`

2. 检索加权  
   对标题、元数据和文档类型加权：

   - 深度科学家案例优先级更高
   - 思维模式模板次之
   - 物理诺奖索引用于补充领域案例

3. 上下文多样化  
   避免结果全部被模板文档占满。现在会尽量混合：

   - thinking pattern
   - deep scientist case
   - physics Nobel index

4. 输出诊断  
   `research_assistant.py` 现在会输出：

   - matched terms
   - retrieval diagnostics
   - 每个假设对应的启发模式
   - 支持该假设的检索来源

5. 自动评测  
   新增 `evaluate_rag.py`，用 7 个典型科研问题检查模式选择和检索结果。

## 检查结果

最新评测：

```text
Total: 7
Passed: 7
Failed: 0
```

代表性结果：

| 查询 | 命中结果 |
|---|---|
| battery cathode energy density | Goodenough + 材料结构-性能-机制推理 |
| perovskite solar cell lifetime | 材料结构-性能-机制推理 + 长期异常追踪 |
| mRNA inflammation | Karikó + 长期异常追踪 |
| bacterial immune mechanism gene editing | Doudna + 自然机制迁移 |
| gravitational signal detector | LIGO 2017 三位物理诺奖得主 + 仪器方法发明 |
| quantum signal artefact | 现象驱动发现 + 关键实验验证 |
| theory model disorder fluctuations | Feynman + 理论模型构造 |

## 当前局限

- 仍然是本地 BM25 风格检索，不是语义向量检索。
- 物理诺奖 60 位资料目前主要是官方索引和元数据，不是全文切块。
- `draft_answer` 是启发式草稿，不等于真正 LLM 生成答案。
- 对中文长问题的语义理解仍依赖关键词扩展，后续应接 embedding。

## 下一步建议

进入第四阶段前，可以选择两条路线：

1. 工程路线：接 OpenAI embeddings + FAISS，做真正向量 RAG。
2. 展示路线：先做 Streamlit 前端，把当前 MVP 包成可演示系统。

