# ScientistMind-Agent 第一阶段成果

本文件夹对应暑研第 1-2 周任务：搞清楚什么叫“科学家思维”。

## 已完成内容

- `scientist_case_analysis.md`：四位科学家的结构化案例分析报告。
- `scientist_cases.json`：可供后续 RAG / Agent 使用的机器可读案例库。
- `case_collection_template.csv`：继续扩展科学家案例时使用的表格模板。
- `source_list.md`：已核对的主要资料来源。
- `physics_nobel_60_reading_index.md`：60 位物理诺贝尔奖得主的扩展阅读索引。
- `physics_nobel_60_reading_index.json`：60 位物理诺奖得主的机器可读资料索引。
- `physics_60_candidate_resource_urls.tsv`：每位得主的官方 lecture / biographical / interview 候选链接。
- `nobel_physics_api_recent.json`：诺奖官方 API 返回的原始物理奖数据。
- `laureate_details/`：60 位物理奖得主的官方详情接口缓存。

## 第一阶段目标

不要急着训练 Agent。先把科学家的研究过程拆成可复用的结构：

1. 发现了什么
2. 如何发现
3. 关键转折点
4. 提出了什么假设
5. 设计/依赖了什么实验或验证
6. 可抽象成什么思维模式

## 当前结论

初步可以把“科学家思维”定义为：

> 面对复杂未知问题时，科学家通过问题重构、机制建模、异常追踪、跨领域迁移和实验验证，把模糊现象转化为可检验假设的过程。

这不是“聪明人格”的模拟，而是一套可以结构化、检索、组合和复用的研究推理流程。

## 下一步

第二阶段可以直接基于 `scientist_cases.json` 抽取 `thinking_patterns.json`：

- Feynman：质疑假设 -> 简化问题 -> 构造模型 -> 反复验证
- Goodenough：结构分析 -> 性能瓶颈 -> 机制推理 -> 材料设计
- Doudna：自然机制 -> 分子工具化 -> 可编程系统 -> 应用边界
- Karikó：长期异常追踪 -> 障碍定位 -> 分子修饰 -> 功能验证

## 物理诺奖扩展说明

本阶段新增了 60 位物理诺贝尔奖得主的资料索引，覆盖 2025 年到 2003 年的物理奖得主。每位得主包含：

1. 诺奖年份
2. 官方获奖动机
3. 官方 facts 页面
4. Nobel lecture / article 候选页面
5. biographical / memoir 候选页面
6. interview 候选页面
7. 初步思维模式标签
8. 可转化为 Agent 模板的动作链种子

注意：当前扩展索引保存的是“官方来源入口 + 初步结构化标签”，不是全文语料库。后续做 RAG 时，应从这些链接中抓取或人工摘录短片段，再进入切块、向量化和引用管理流程。
