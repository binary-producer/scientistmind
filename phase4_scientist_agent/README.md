# ScientistMind-Agent 第四阶段：第一个 Scientist Agent

本阶段对应暑研第 4-6 周任务：做第一个科研辅助 Agent。

## 架构

```text
Research Problem
-> Problem Analyzer
-> Hypothesis Generator
-> Experiment Planner
-> Evaluation Planner
```

## 文件

- `scientist_agent.py`：主 Agent，实现四个模块。
- `evaluate_agent.py`：检查 Agent 是否能在典型问题上输出正确领域、模式、假设和实验计划。
- `outputs/`：使用 `--save` 时保存 JSON 和 Markdown 报告。
- `agent_check_notes.md`：第四阶段检查记录。

## 运行

```text
.\.venv\Scripts\python.exe phase4_scientist_agent\scientist_agent.py "How can we improve the lifetime of perovskite solar cells?"
```

保存报告：

```text
.\.venv\Scripts\python.exe phase4_scientist_agent\scientist_agent.py "How can we improve the lifetime of perovskite solar cells?" --save
```

检查：

```text
.\.venv\Scripts\python.exe phase4_scientist_agent\evaluate_agent.py
```

## 当前能力

Agent 会自动：

1. 调用第三阶段 RAG
2. 选择科学家思维模式
3. 判断问题领域
4. 输出问题拆解
5. 生成 3 个假设
6. 规划对应实验
7. 给出评价指标和评测维度
8. 给每条假设打质量分
9. 输出风险分析
10. 生成 6 周项目路线图

这已经是一个完整的 ScientistMind-Agent v1 工作流雏形。

## 检查结果

当前自动评测：

```text
Total: 6
Passed: 6
Failed: 0
```

详见 `agent_check_notes.md`。
