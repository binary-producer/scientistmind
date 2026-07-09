# ScientistMind-Agent 第二阶段成果

本阶段对应暑研第 2-3 周任务：建立科学家思维模式库。

## 输入

来自第一阶段：

- `phase1_scientist_thinking/scientist_cases.json`
- `phase1_scientist_thinking/physics_nobel_60_reading_index.json`

## 输出

- `thinking_patterns.json`：Agent 可读取的思维模式库，当前 15 个模式。
- `thinking_patterns.md`：可读版模式库。
- `pattern_selector_rules.json`：根据科研问题选择思维模式的规则。
- `prompt_templates.json`：每种模式对应的提示词模板。
- `build_thinking_patterns.py`：从第一阶段数据库重建模式库的脚本。
- `select_pattern.py`：输入科研问题后，推荐适合调用的思维模式。

## 模式字段

每个模式包含：

- 一句话定义
- 核心问题
- 研究逻辑
- 输入信号
- 推荐输出结构
- 示例科研问题
- 常见失败模式
- 反思 / 质疑问题
- 来源科学家或来源索引
- Agent 动作链

这样它既可以放进暑研报告中解释，也可以直接给 Agent 作为结构化推理模板。

## 当前模式类型

深度案例模式，当前 10 个：

- Feynman：第一性原理与模型重构
- Goodenough：材料结构-性能-机制推理
- Doudna：自然机制迁移与工具化
- Kariko：长期异常追踪与障碍清除
- Curie：信号引导的微量成分分离
- Tu Youyou：历史经验到活性机制转译
- McClintock：复杂表型模式追踪
- Fleming：污染作为机制线索
- Sanger：分子拆解与序列重构
- Hodgkin：间接图像到结构推断

物理诺奖扩展模式，当前 5 个：

- 现象驱动发现
- 仪器与方法发明
- 理论模型构造
- 关键实验验证
- 通用科研推理

## 本阶段目标

把“科学家思维”从人物故事转化为可复用模板：

```text
科研问题
-> 选择思维模式
-> 按动作链分析
-> 生成假设
-> 设计验证方案
```

## 本地试运行

推荐从项目根目录使用虚拟环境运行：

```powershell
.\.venv\Scripts\python.exe phase2_thinking_patterns\select_pattern.py "How can we improve the lifetime of perovskite solar cells?"
```

如果已经在本目录且环境已激活，也可以运行：

```powershell
python select_pattern.py "How can we improve the lifetime of perovskite solar cells?"
```

另一个适合测试扩展数据库的例子：

```powershell
.\.venv\Scripts\python.exe phase2_thinking_patterns\select_pattern.py "How can we infer a protein sequence from fragments?"
```

输出会给出推荐模式、匹配关键词、核心问题和动作链。

## 数据库扩展后的同步

如果运行了：

```powershell
.\.venv\Scripts\python.exe tools\expand_scientistmind_database.py
```

以下文件会同步更新：

- `thinking_patterns.json`
- `pattern_selector_rules.json`
- `prompt_templates.json`
- `phase3_rag_prototype/rag_corpus.jsonl`

脚本按模式 ID 更新，不会重复写入同一个模式。
