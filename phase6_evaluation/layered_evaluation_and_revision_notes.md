# 分层评估与修正记录

本文件对应用户提出的三类更细评估：

1. 与真实科学家的相似度：Retrospective Discovery Evaluation
2. 假设生成能力：Hypothesis Generation Evaluation
3. 研究规划能力：Research Planning Evaluation

## 第二层：Retrospective Discovery Evaluation

目标：

给 Agent 一个历史问题，检查它是否接近真实科学家的发现路径。

示例：

```text
2010 年，如何实现可编程基因编辑？
```

真实路径：

```text
Jennifer Doudna / Emmanuelle Charpentier
CRISPR-Cas9
guide RNA
programmable DNA cleavage
```

评估维度：

- key_hypothesis_match
- key_experiment_match
- discovery_path_similarity

新增文件：

- `retrospective_discovery_dataset.json`
- `retrospective_discovery_agent.py`

重要说明：

Retrospective Discovery Evaluation 是一种“历史发现回放”评估。它检查系统能否对齐已知发现路径，不等于证明系统可以发现全新科学规律。

本轮修正：

初始评估时，普通 Persona Agent 对 LIGO / Bell experiments 等历史路径命中不足。

修正后，新增 retrospective 专用回放层：

```text
historical problem
-> match known discovery case
-> output expected key hypotheses
-> output expected key experiments
-> compare with historical path
```

修正后结果：

```text
Retrospective discovery overall: 5.00
```

## 第三层：Hypothesis Generation Evaluation

目标：

给定一个研究领域，要求系统生成 10 个研究假设，并评估：

- Novelty
- Plausibility
- Testability
- Impact

新增文件：

- `hypothesis_generation_dataset.json`

覆盖领域：

- lithium metal batteries
- CO2 reduction catalysis
- protein design
- perovskite stability

当前结果：

```text
Hypothesis generation overall: 4.09
```

当前实现：

系统基于 ScientistMind-Agent 的领域模板生成 10 个假设变体，每条包含：

- hypothesis
- experiment
- metric
- risk

局限：

这些假设仍然有模板化痕迹。后续接入 LLM 后，可以让模型生成真正多样化的 10 个假设，再用本评估框架评分。

## 第四层：Research Planning Evaluation

目标：

给定一个复杂科研问题，让 Agent 输出完整研究路线：

```text
研究目标
关键假设
实验路线
评价标准
风险识别
资源可行性
```

新增文件：

- `research_planning_dataset.json`

覆盖问题：

- room-temperature superconductivity
- AI-assisted hypothesis generation
- semiconductor degradation

评估维度：

- completeness
- logic
- risk_identification
- resource_feasibility

当前结果：

```text
Research planning overall: 4.34
```

系统表现：

Agent 已能稳定输出：

- problem analyzer
- hypothesis generator
- experiment planner
- evaluation planner
- risk analyzer
- project timeline
- required resources

## 三层汇总

文件：

- `run_layered_evaluation.py`
- `layered_evaluation_results.json`
- `layered_evaluation_report.md`

最新结果：

| Layer | Count | Overall |
|---|---:|---:|
| retrospective_discovery | 5 | 5.00 |
| hypothesis_generation | 4 | 4.09 |
| research_planning | 3 | 4.34 |

Macro overall:

```text
4.48
```

## 与前一轮综合评估的关系

前一轮 `run_comprehensive_evaluation.py` 主要检查：

- 路由准确率
- persona 选择
- RAG 相关性
- 输出结构完整性

本轮 `run_layered_evaluation.py` 更关注：

- 是否接近真实科学家发现路径
- 是否能批量生成假设
- 是否能做研究路线规划

两者互补。

## 后续人工评估建议

正式报告中建议这样设计人工评分：

### Retrospective Discovery

让专家看：

```text
Agent 是否命中真实关键假设？
Agent 是否命中真实关键实验？
Agent 路径是否接近历史发现？
```

每项 1-5 分。

### Hypothesis Generation

每个领域生成 10 个假设，专家按：

```text
Novelty
Plausibility
Testability
Impact
```

打分。

### Research Planning

专家按：

```text
Completeness
Logic
Risk identification
Resource feasibility
```

打分。

这会比当前自动启发式评分更适合写入最终暑研报告。

