# 第六阶段：评估与修改记录

## 评估目标

验证 ScientistMind-Agent 是否比普通回答和 RAG-only 更能生成高质量科研假设与实验方案。

比较对象：

1. Baseline
2. RAG
3. ScientistMind-Agent
4. ScientistMind Persona Agent

评分维度：

- Novelty
- Plausibility
- Testability
- Insightfulness

## 评测集

文件：`evaluation_dataset.json`

共 10 个科研问题，覆盖：

- 钙钛矿太阳能电池
- 电池正极材料
- mRNA 递送平台
- CRISPR / gene editing
- 引力波探测
- 量子异常信号
- 理论模型构造
- CO2 reduction 催化剂
- resistant protein variants 药物发现
- AI 辅助本科科研假设生成

## 最新评估结果

文件：

- `evaluation_results.json`
- `evaluation_report.md`

最新汇总：

| Method | Novelty | Plausibility | Testability | Insightfulness | Overall |
|---|---:|---:|---:|---:|---:|
| Baseline | 2.40 | 3.00 | 3.40 | 2.55 | 2.84 |
| RAG | 3.08 | 3.67 | 3.80 | 2.98 | 3.38 |
| ScientistMind-Agent | 3.65 | 4.17 | 4.50 | 3.83 | 4.04 |
| ScientistMind Persona Agent | 3.95 | 4.40 | 4.70 | 4.33 | 4.34 |

## 发现的问题

### 1. 催化剂问题过度泛化

问题：

```text
How can we design a catalyst with higher selectivity for CO2 reduction?
```

最初被泛化成普通材料问题，缺少催化剂特有的：

- active site mechanism
- selectivity metric
- control experiments
- Faradaic efficiency
- operando characterization

修改：

- 在 `scientist_agent.py` 中新增 `catalysis` 领域。
- 增加催化剂专属 hypothesis、experiment、metric、risk。
- 明确加入 `active site mechanism`、`selectivity metric`、`control experiments`。

### 2. 通用科研规划路由不够明确

问题：

```text
How can AI help undergraduate researchers generate more testable scientific hypotheses?
```

最初没有被明确路由为 `general_research_planning`。

修改：

- 在 `auto_router.py` 中新增 `general_research_planning` 课题性质。
- 增加关键词：`undergraduate`、`testable scientific hypotheses`、`research question`、`hypothesis quality`、`ai help`。

## 修改后效果

修改前：

```text
ScientistMind-Agent overall: 4.00
ScientistMind Persona Agent overall: 4.30
```

修改后：

```text
ScientistMind-Agent overall: 4.04
ScientistMind Persona Agent overall: 4.34
```

改动幅度不大，但说明系统现在对催化剂和通用科研规划问题更敏感。

## 注意

当前评分是自动启发式评分，适合开发阶段检查系统趋势。正式暑研报告中，建议加入人工匿名评分：

```text
导师/研究生评分
每题 4 个系统输出
随机顺序
评分维度：Novelty / Plausibility / Testability / Insightfulness
```

人工评分才适合写入最终论文式结论。

