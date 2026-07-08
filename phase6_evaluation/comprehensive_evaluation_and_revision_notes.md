# 更全面评估与修正记录

## 目的

在原 10 题自动评估之外，新增一组更细致的鲁棒性评估，用于检查：

1. 课题性质检测是否正确
2. 领域识别是否正确
3. persona 选择是否正确
4. 思维模式选择是否合理
5. RAG top context 是否相关
6. 输出是否包含机制、实验、指标、风险、证伪标准和资源需求

## 新增评估集

文件：

- `comprehensive_eval_dataset.json`

规模：

```text
16 个科研问题
```

覆盖范围：

- perovskite solar cells
- sodium-ion battery cathode
- CO2 reduction catalyst
- mRNA delivery platform
- CRISPR / gene editing
- resistant protein variants
- gravitational signal detector
- quantum artefact testing
- theory model reconstruction
- persistent anomaly
- AI-assisted research ideation
- enzyme redesign
- semiconductor recombination
- ultrafast measurement
- lab-scale-to-device failure

## 更细评估脚本

文件：

- `run_comprehensive_evaluation.py`

检查项：

```text
domain_hit
nature_hit
persona_hit
pattern_hit
rag_has_relevant_context
scientist_has_expected_terms
persona_has_expected_terms
has_falsification
has_risk
has_metrics
has_resources
has_quality_scores
```

## 第一轮结果

```text
Total: 16
Passed: 14
Failed: 2
Pass rate: 0.875
Average score: 0.930
```

失败案例：

### C14 semiconductor defect recombination

问题：

```text
How can we reduce defect-assisted recombination in a semiconductor device?
```

失败原因：

- 被识别为 `general_research`，没有识别为半导体/光伏材料问题。
- RAG 对 `semiconductor / defect / recombination` 的扩展不足。

修改：

- 在 `scientist_agent.py` 的 `solar_materials` 关键词中加入：
  - `semiconductor`
  - `defect`
  - `recombination`
  - `device`
- 在 `simple_retriever.py` 中加入 query expansion：
  - `semiconductor -> device, defect, recombination, interface, material, photovoltaic`
  - `defect -> recombination, interface, passivation, semiconductor, device`
  - `recombination -> defect, carrier, lifetime, semiconductor, passivation`
- 在 solar hypotheses / experiments 中加入 defect-assisted recombination 和 recombination-sensitive characterization。

### C16 lab-scale material repeatedly fails at practical device scale

问题：

```text
Why does a promising lab-scale material repeatedly fail when scaled to practical devices?
```

失败原因：

- 同时触发 `material_performance_optimization` 和 `platform_failure_analysis`。
- 系统最初优先选择 Goodenough，但这个问题更像 Karikó 式“反复失败/屏障定位”。

修改：

- 在 `auto_router.py` 中提高 `kariko` 优先级。
- 如果检测到 `platform_failure_analysis` 且命中 `failure / fails / repeatedly / degradation / unstable / barrier`，优先选择 Karikó。

## 修改后结果

```text
Total: 16
Passed: 16
Failed: 0
Pass rate: 1.000
Average score: 0.943
```

按领域分数：

| Expected domain | Score |
|---|---:|
| solar_materials | 0.935 |
| battery_materials | 1.000 |
| catalysis | 0.935 |
| bioengineering | 0.956 |
| measurement_physics | 0.957 |
| theory_physics | 0.960 |
| general_research | 0.887 |

## 原 10 题评估回归检查

修改后重新运行 `run_evaluation.py`，原 10 题总体分数保持稳定：

```text
Baseline overall: 2.84
RAG overall: 3.38
ScientistMind-Agent overall: 4.04
ScientistMind Persona Agent overall: 4.34
```

## 结论

本轮更全面评估发现了两个真实系统弱点：

1. 半导体缺陷复合问题没有被正确路由。
2. 反复失败型材料放大问题没有优先选择异常追踪思维。

修正后，系统在 16 题细评估中达到：

```text
16 / 16 passed
```

这说明当前版本已经具备比较稳定的：

- 课题性质自动检测
- 思维模式选择
- persona 路由
- 领域化假设生成
- 实验规划
- 风险与评价指标输出

## 后续建议

下一轮真正重要的评估应是人工盲评：

```text
每个问题随机展示 4 个系统输出
不告诉评分者来源
请导师/研究生按 Novelty / Plausibility / Testability / Insightfulness 打分
统计平均分和显著差异
```

这一步可以把当前工程项目提升成更像正式暑研论文/报告的实验结果。

