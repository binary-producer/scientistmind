# ScientistMind-Agent 第一阶段成果

本文件夹对应暑研第 1-2 周任务：搞清楚什么叫“科学家思维”，并把科学家研究过程整理成可供后续 RAG / Agent 使用的结构化数据库。

## 已完成内容

- `scientist_cases.json`：12 个科学家深度案例，字段格式统一，可供 RAG / Agent 读取。
- `scientist_case_analysis.md`：早期四位科学家的结构化案例分析报告。
- `scientist_cases_source_audit.md`：新增深度案例的来源审计表。
- `scientist_cases_source_audit.json`：机器可读来源审计表。
- `case_collection_template.csv`：继续扩展科学家案例时使用的表格模板。
- `source_list.md`：已核对的主要资料来源。
- `physics_nobel_60_reading_index.md`：60 位物理诺贝尔奖得主的扩展阅读索引。
- `physics_nobel_60_reading_index.json`：60 位物理诺奖得主的机器可读资料索引。
- `physics_60_candidate_resource_urls.tsv`：每位得主的官方 lecture / biographical / interview 候选链接。
- `nobel_physics_api_recent.json`：诺奖官方 API 返回的原始物理奖数据。
- `laureate_details/`：60 位物理奖得主的官方详情接口缓存。

## 当前深度案例

原始深度案例：

- Richard Feynman：第一性原理与模型重构
- John B. Goodenough：材料结构-性能-机制推理
- Jennifer Doudna：自然机制迁移与工具化
- Katalin Kariko：长期异常追踪与障碍清除

新增深度案例：

- Marie Curie：信号引导的微量成分分离
- Albert Einstein：异常到量子表述重构
- Barbara McClintock：复杂表型模式追踪
- Tu Youyou：历史经验到活性机制转译
- Alexander Fleming：污染作为机制线索
- Frederick Sanger：分子拆解与序列重构
- Dorothy Crowfoot Hodgkin：间接图像到结构推断
- Peter Higgs：理论预测实体与实验确认

## 案例字段格式

`scientist_cases.json` 中每条案例保持同一字段结构：

- `id`
- `scientist`
- `field`
- `source_type`
- `main_discovery`
- `thinking_pattern_name`
- `what_was_discovered`
- `how_it_was_discovered`
- `turning_points`
- `hypothesis`
- `validation`
- `agent_template`
- `suitable_tasks`
- `sources`

新增样本必须保持这个结构，避免破坏 RAG 构建脚本和 Streamlit 数据库页面。

## 第一阶段目标

不要急着训练 Agent。先把科学家的研究过程拆成可复用的结构：

1. 发现了什么
2. 如何发现
3. 关键转折点
4. 提出了什么假设
5. 设计或依赖了什么实验/验证
6. 可抽象成什么思维模式

## 当前结论

初步可以把“科学家思维”定义为：

> 面对复杂未知问题时，科学家通过问题重构、机制建模、异常追踪、跨领域迁移和实验验证，把模糊现象转化为可检验假设的过程。

这不是“聪明人格”的模拟，而是一套可以结构化、检索、组合和复用的研究推理流程。

## 继续扩展数据

从项目根目录运行：

```powershell
python tools\expand_scientistmind_database.py
```

该脚本会按 `id` 追加或更新新增案例，并同步更新第二阶段思维模式库、第三阶段 RAG 语料和来源审计文件。

## 物理诺奖扩展说明

本阶段还包含 60 位物理诺贝尔奖得主的资料索引，覆盖 2025 年到 2003 年的物理奖得主。每位得主包含：

1. 诺奖年份
2. 官方获奖动机
3. 官方 facts 页面
4. Nobel lecture / article 候选页面
5. biographical / memoir 候选页面
6. interview 候选页面
7. 初步思维模式标签
8. 可转化为 Agent 模板的动作链种子

注意：物理诺奖扩展索引保存的是“官方来源入口 + 初步结构化标签”，不是全文语料库。RAG 语料由 `phase3_rag_prototype/build_rag_corpus.py` 从本阶段和第二阶段的结构化文件构建。
