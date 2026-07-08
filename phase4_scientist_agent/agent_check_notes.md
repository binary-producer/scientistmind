# ScientistMind-Agent v1 检查记录

## 当前能力

`scientist_agent.py` 已经实现四段式科研辅助流程：

```text
Research Problem
-> Problem Analyzer
-> Hypothesis Generator
-> Experiment Planner
-> Evaluation Planner
```

## 检查结果

自动评测文件：`agent_eval_results.json`

最新结果：

```text
Total: 6
Passed: 6
Failed: 0
```

测试问题覆盖：

| 问题类型 | 示例 | 结果 |
|---|---|---|
| 钙钛矿太阳能电池寿命 | perovskite solar cells lifetime | 通过 |
| 电池正极材料 | battery cathode energy density | 通过 |
| mRNA 平台失败 | mRNA inflammation and low protein expression | 通过 |
| 引力波探测方法 | gravitational signal detector | 通过 |
| CRISPR 工具化 | bacterial immune mechanism to gene editing tool | 通过 |
| 理论模型构造 | disorder and fluctuations theory model | 通过 |

## 本次增强

新增能力：

1. 更丰富的领域画像  
   每个领域现在包含 domain description、key research questions、risks。

2. 假设质量评分  
   每条假设都有：

   - novelty
   - plausibility
   - testability
   - insightfulness
   - overall weighted score

3. 实验资源与周期  
   每个实验计划包含：

   - required resources
   - estimated effort
   - controls
   - expected observation
   - falsification signal

4. 风险分析  
   增加：

   - domain risks
   - hypothesis-specific risks
   - project risks

5. 项目时间线  
   自动生成 6 周路线图，适合暑研报告或阶段汇报。

## 钙钛矿示例输出

输入：

```text
How can we improve the lifetime of perovskite solar cells?
```

Agent 判断：

```text
Domain: solar_materials
Patterns:
- 材料结构-性能-机制推理
- 长期异常追踪与障碍清除
```

生成假设：

1. Interface passivation can reduce defect-assisted ion migration and slow operational degradation.
2. Composition engineering can improve lattice stability under heat and illumination.
3. Encapsulation or transport-layer modification can block environmental degradation pathways.

对应实验：

1. Accelerated aging under humidity, heat, light, and bias.
2. PL, TRPL, XRD, impedance, and J-V hysteresis before/after aging.
3. Passivation or encapsulation variants against a common baseline.

评价指标：

- T80 lifetime
- power conversion efficiency
- J-V hysteresis
- defect density
- retained performance

## 当前局限

- 仍是规则 + 本地 RAG + 启发式生成，不是真正调用大模型生成完整自然语言答案。
- 假设库仍带有领域模板化成分，还需要更多真实论文和实验案例增强。
- 目前没有前端界面。

## 下一步

第五阶段可以加入科学家 persona / mode：

```text
mode = Feynman
mode = Goodenough
mode = Doudna
mode = Kariko
mode = Curie
```

让同一个科研问题可以用不同科学家思维风格生成不同版本的假设和实验方案。
