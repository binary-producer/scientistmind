# ScientistMind-Agent 第二阶段成果

本阶段对应暑研第 2-3 周任务：建立科学家思维模式库。

## 输入

来自第一阶段：

- `phase1_scientist_thinking/scientist_cases.json`
- `phase1_scientist_thinking/physics_nobel_60_reading_index.json`

## 输出

- `thinking_patterns.json`：Agent 可读取的思维模式库。
- `thinking_patterns.md`：可读版模式库。
- `pattern_selector_rules.json`：根据科研问题选择思维模式的规则。
- `prompt_templates.json`：每种模式对应的提示词模板。
- `build_thinking_patterns.py`：从第一阶段数据库重建模式库的脚本。
- `select_pattern.py`：输入科研问题后，推荐适合调用的思维模式。

## 增强版字段

每个模式现在不仅包含动作链，还包含：

- 一句话定义
- 核心问题
- 研究逻辑
- 输入信号
- 推荐输出结构
- 示例科研问题
- 常见失败模式
- 反思/质疑问题

这样它既可以放进暑研报告中解释，也可以直接给 Agent 作为结构化推理模板。

## 本阶段目标

把“科学家思维”从人物故事转化为可复用模板：

```text
科研问题
-> 选择思维模式
-> 按动作链分析
-> 生成假设
-> 设计验证方案
```

## 当前模式类型

深度案例模式：

- Feynman：第一性原理与模型重构
- Goodenough：材料结构-性能-机制推理
- Doudna：自然机制迁移与工具化
- Karikó：长期异常追踪与障碍清除

物理诺奖扩展模式：

- 现象驱动发现
- 仪器与方法发明
- 理论模型构造
- 关键实验验证
- 通用科研推理

## 下一步

第三阶段可以基于这些文件搭建一个最小 RAG：

1. 读取 `thinking_patterns.json`
2. 读取第一阶段资料索引
3. 用户输入科研问题
4. 用 `pattern_selector_rules.json` 选择模式
5. 用 `prompt_templates.json` 生成结构化回答

## 本地试运行

示例：

```text
.\.venv\Scripts\python.exe phase2_thinking_patterns\select_pattern.py "How can we improve the lifetime of perovskite solar cells?"
```

输出会给出推荐模式、匹配关键词、核心问题和动作链。
