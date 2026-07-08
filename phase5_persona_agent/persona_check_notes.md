# ScientistMind Persona Agent 检查记录

## 当前能力

第五阶段已经加入科学家 persona / mode。

支持模式：

- `feynman`
- `goodenough`
- `doudna`
- `kariko`
- `curie`
- `einstein`

每个 persona 会影响：

1. 问题重构方式
2. 引导问题
3. 假设解释方式
4. 实验偏好
5. 额外控制实验
6. LLM prompt

## 自动路由功能

新增 `auto_router.py`，可以自动检测输入研究课题的性质，并选择合适的思维模式和 persona。

支持识别的课题性质：

- 材料性能优化型
- 平台失败/异常追踪型
- 生物机制工具化型
- 测量/仪器方法发明型
- 理论模型重构型
- 异常现象发现型
- 通用科研规划型

输出包括：

1. detected domain
2. detected research nature
3. matched keywords
4. selected persona
5. selected thinking patterns
6. routing explanation

## 检查结果

自动评测文件：`persona_eval_results.json`

最新结果：

```text
Total: 5
Passed: 5
Failed: 0
```

自动路由评测文件：`auto_router_eval_results.json`

最新结果：

```text
Total: 7
Passed: 7
Failed: 0
```

检查覆盖：

| 模式 | 测试点 | 结果 |
|---|---|---|
| Goodenough | structure-property control | 通过 |
| Karikó | before-after barrier control | 通过 |
| Doudna | off-target control | 通过 |
| Feynman | falsification control | 通过 |
| Curie | background / repeated measurement control | 通过 |

## 示例

输入：

```text
How can we improve the lifetime of perovskite solar cells?
```

Goodenough 模式会强调：

```text
performance bottleneck
-> material constraints
-> structure-property mechanism
-> characterization before/after testing
```

自动路由判断：

```text
课题性质：材料性能优化型
领域：solar_materials
匹配关键词：perovskite, solar, lifetime
自动选择：Goodenough 模式
推荐思维模式：材料结构-性能-机制推理 + 长期异常追踪
```

Karikó 模式会强调：

```text
repeated failure pattern
-> hidden barrier
-> minimal modification
-> before-after validation
```

Curie 模式会强调：

```text
persistent anomaly
-> repeated quantitative measurement
-> background subtraction
-> contamination controls
```

## 当前局限

- 目前 persona 主要影响推理框架和实验控制，还没有真正调用大模型改写完整自然语言回答。
- 不同 persona 的基础假设仍来自第四阶段 Agent，因此内容差异主要体现在解释和验证策略上。
- 后续接入 LLM 后，persona 差异会更明显。

## 下一步

第六阶段可以进入评估实验：

```text
Baseline GPT
RAG GPT
ScientistMind-Agent
ScientistMind Persona Agent
```

评分维度：

- Novelty
- Plausibility
- Testability
- Insightfulness
