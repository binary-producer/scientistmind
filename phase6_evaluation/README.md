# ScientistMind-Agent 第六阶段：评估与修改

本阶段对应暑研第 8-10 周任务：评估实验。

## 比较对象

```text
Baseline
RAG
ScientistMind-Agent
ScientistMind Persona Agent
```

## 评分维度

- Novelty
- Plausibility
- Testability
- Insightfulness

## 文件

- `evaluation_dataset.json`：10 个科研问题评测集。
- `run_evaluation.py`：生成四组输出并自动评分。
- `evaluation_results.json`：完整评测结果。
- `evaluation_report.md`：可读版评测报告。
- `evaluation_and_revision_notes.md`：评估发现的问题与修改记录。
- `comprehensive_eval_dataset.json`：更全面的 16 题鲁棒性评估集。
- `run_comprehensive_evaluation.py`：更细致的路由、检索、输出结构检查脚本。
- `comprehensive_evaluation_results.json`：更全面评估结果。
- `comprehensive_evaluation_report.md`：更全面评估报告。
- `comprehensive_evaluation_and_revision_notes.md`：更全面评估与修正记录。
- `retrospective_discovery_dataset.json`：历史发现回放评估集。
- `hypothesis_generation_dataset.json`：假设生成能力评估集。
- `research_planning_dataset.json`：研究规划能力评估集。
- `run_layered_evaluation.py`：分层评估脚本。
- `layered_evaluation_results.json`：分层评估结果。
- `layered_evaluation_report.md`：分层评估报告。
- `layered_evaluation_and_revision_notes.md`：分层评估与修正记录。
- `robustness_eval_dataset.json`：中文、混合领域、模糊输入鲁棒性评估集。
- `run_robustness_evaluation.py`：鲁棒性评估脚本。
- `robustness_evaluation_results.json`：鲁棒性评估结果。
- `robustness_evaluation_report.md`：鲁棒性评估报告。
- `robustness_evaluation_and_revision_notes.md`：鲁棒性评估与修正记录。

## 运行

```text
.\.venv\Scripts\python.exe phase6_evaluation\run_evaluation.py
```

## 说明

当前评分是自动启发式评分，用于开发期检查系统是否朝正确方向改进。正式暑研报告中，建议请导师或研究生匿名打分替代自动分数。

最新自动评估显示：

```text
Baseline overall: 2.84
RAG overall: 3.38
ScientistMind-Agent overall: 4.04
ScientistMind Persona Agent overall: 4.34
```

更全面评估结果：

```text
Total: 16
Passed: 16
Failed: 0
Pass rate: 1.000
Average score: 0.943
```

分层评估结果：

```text
Retrospective discovery overall: 5.00
Hypothesis generation overall: 4.09
Research planning overall: 4.34
Macro overall: 4.48
```

鲁棒性评估结果：

```text
Total: 12
Passed: 12
Failed: 0
Pass rate: 1.000
Average score: 0.986
```
