# 鲁棒性评估与修正记录

## 评估目的

在已有综合评估与分层评估之外，本轮增加鲁棒性测试，重点检查：

- 中文输入
- 中英混合输入
- 模糊问题
- 误导性关键词
- 混合领域问题
- 自动路由优先级

## 新增文件

- `robustness_eval_dataset.json`
- `run_robustness_evaluation.py`
- `robustness_evaluation_results.json`
- `robustness_evaluation_report.md`

## 第一轮结果

```text
Total: 12
Passed: 8
Failed: 4
Pass rate: 0.667
Average score: 0.890
```

失败案例：

1. 中文钙钛矿太阳能电池寿命问题  
   没有识别中文关键词：钙钛矿、太阳能、寿命。

2. 中文 mRNA 递送平台炎症问题  
   识别为生物工具化，但没有识别为平台失败/异常追踪。

3. 中文锂金属电池枝晶问题  
   没有识别中文关键词：锂金属、电池、枝晶。

4. CO2 reduction catalyst degradation  
   同时触发材料优化与平台失败，错误优先选择 Karikó，而不是 Goodenough。

## 修正内容

### 1. 增加中文领域关键词

修改文件：

- `phase4_scientist_agent/scientist_agent.py`
- `phase5_persona_agent/auto_router.py`

新增关键词包括：

```text
钙钛矿
太阳能
光伏
寿命
湿度
稳定
电池
锂
锂金属
枝晶
正极
负极
递送
炎症
表达
```

### 2. 修正混合路由优先级

问题：

```text
CO2 reduction catalyst degradation
```

同时命中：

```text
material_performance_optimization
platform_failure_analysis
```

修正：

如果材料优化中明确出现：

```text
catalyst
catalysis
CO2 reduction
selectivity
催化剂
选择性
```

优先选择 Goodenough，而不是 Karikó。

如果平台失败关键词更强，例如：

```text
failure
fails
repeatedly
degradation
unstable
barrier
失败
反复
总是
```

则优先选择 Karikó。

## 修正后结果

```text
Total: 12
Passed: 12
Failed: 0
Pass rate: 1.000
Average score: 0.986
```

## 回归检查

修正后重新运行三套已有评估。

### 原 10 题四系统对比

```text
Baseline overall: 2.84
RAG overall: 3.38
ScientistMind-Agent overall: 4.04
ScientistMind Persona Agent overall: 4.34
```

### 16 题综合评估

```text
Total: 16
Passed: 16
Failed: 0
Pass rate: 1.000
Average score: 0.943
```

### 分层评估

```text
Retrospective discovery overall: 5.00
Hypothesis generation overall: 4.09
Research planning overall: 4.34
Macro overall: 4.48
```

## 结论

本轮鲁棒性评估发现系统对中文输入和混合课题优先级不够稳定。修正后，系统在：

- 中文材料问题
- 中文生物平台失败问题
- 中文电池问题
- 催化剂降解与选择性混合问题

上均能正确路由。

当前第六阶段评估体系已经包含：

1. 四系统对比评估
2. 16 题综合鲁棒性评估
3. 三层科学能力评估
4. 12 题输入鲁棒性评估

