# ScientistMind 思维模式库 v0.1

本文件由第一阶段案例库生成，用于第二阶段：建立可被 Agent 调用的科学家思维模板。

## 什么是“思维模式”

这里的“科学家思维模式”不是模仿某位科学家的语气或人格，而是从真实科研案例中抽取出来的研究动作链。

一个模式通常包含：

1. 它适合处理什么类型的问题
2. 它默认先问什么核心问题
3. 它如何把模糊问题变成假设
4. 它如何要求证据或实验验证
5. 它容易犯什么错误

因此，ScientistMind-Agent 调用的不是“名人风格”，而是“问题处理策略”。

## 模式总览

| ID | 中文名 | 一句话定义 | 适合问题 |
|---|---|---|---|
| `first_principles_model_reconstruction` | 第一性原理与模型重构 | 把复杂问题拆回最基本的物理量、约束和假设，再重建一个更简洁的解释模型。 | theoretical puzzles; model simplification; conceptual contradictions |
| `long_term_anomaly_tracking` | 长期异常追踪与障碍清除 | 把反复失败视为机制线索，定位阻碍平台成功的关键屏障，并通过最小修改解除它。 | platform technologies; drug delivery; RNA therapeutics |
| `material_structure_property_mechanism` | 材料结构-性能-机制推理 | 从目标性能倒推材料结构、组成、能级和传输机制，再提出候选材料与验证实验。 | battery materials; catalysts; semiconductors |
| `natural_mechanism_transfer_tool_building` | 自然机制迁移与工具化 | 从自然系统已经演化出的机制中识别可控变量，并将其简化、改造成科研或工程工具。 | synthetic biology; protein design; molecular diagnostics |
| `experimental_validation` | 关键实验验证 | 把理论争议或机制猜想变成一个能够区分竞争解释的关键实验。 | theory dispute; causal mechanism testing; quantum foundations |
| `instrument_method_invention` | 仪器与方法发明 | 先识别现有技术看不见、测不准或控不了的瓶颈，再发明新方法打开研究空间。 | measurement bottlenecks; precision spectroscopy; detector design |
| `phenomenon_driven_discovery` | 现象驱动发现 | 从新信号、异常现象或意外观测出发，排除假象后建立新的物理解释。 | unexpected observations; new measurement signals; astronomy and particle physics discoveries |
| `research_reasoning_case` | 通用科研推理 | 当问题还很模糊时，先把它整理成研究目标、关键变量、假设和下一步证据。 | early-stage research ideation; unclear research questions; interdisciplinary exploration |
| `theory_model_construction` | 理论模型构造 | 用清晰的概念、数学结构或物理图像，把复杂现象压缩成可推导、可比较、可预测的模型。 | theoretical physics; complex systems; cosmology |

## 详细模板

### First-Principles Model Reconstruction

- 中文名：第一性原理与模型重构
- 一句话定义：把复杂问题拆回最基本的物理量、约束和假设，再重建一个更简洁的解释模型。
- 核心问题：Which assumption is making the problem unnecessarily complex or inconsistent?
- 适合：theoretical puzzles; model simplification; conceptual contradictions; mechanism clarification
- 避免：the user mainly needs literature coverage; the question is purely engineering implementation
- 输出重点：hidden assumptions; simplified model; testable implications; known constraints
- 来源科学家示例：Richard Feynman

研究逻辑：

- 先找出理论或解释中的矛盾点，而不是急着增加参数。
- 区分真正必要的实体和只是历史遗留下来的表述方式。
- 用更少的变量重建模型，并要求它仍能解释已知事实。
- 最后把新模型变成可检验预测，而不是停留在漂亮直觉。

输入信号：

- 现有模型很复杂但解释力有限
- 不同理论之间存在概念冲突
- 研究者怀疑某个常用假设并非必要
- 问题中出现无穷大、不自洽或边界条件混乱

动作链：

1. Identify conceptual contradiction
2. Question hidden assumption
3. Remove or simplify unnecessary entity
4. Build alternative model
5. Test against known constraints
6. Reformulate in simpler representation

推荐输出结构：

1. Problem restatement from first principles
2. Hidden assumptions to challenge
3. Minimal model
4. Predictions or constraints
5. What would falsify this model

示例问题：

- Can dark matter alternatives be reframed by modifying gravity assumptions?
- What is the simplest model explaining anomalous transport in this material?
- Which assumption makes this biological mechanism look more complex than it is?

常见失败模式：

- 过度简化，忽略真实系统中的关键变量
- 把数学优雅误认为实验正确
- 质疑假设后没有给出可检验替代模型

反思/质疑问题：

- 这个模型删掉的变量真的不重要吗？
- 它是否能解释已有反例？
- 有没有一个实验能把它和旧模型区分开？

### Long-Term Anomaly Tracking and Barrier Removal

- 中文名：长期异常追踪与障碍清除
- 一句话定义：把反复失败视为机制线索，定位阻碍平台成功的关键屏障，并通过最小修改解除它。
- 核心问题：What repeated failure pattern is actually pointing to the key mechanism?
- 适合：platform technologies; drug delivery; RNA therapeutics; failure analysis
- 避免：failures are random and not reproducible; there is no plausible high-value platform
- 输出重点：failure pattern; hidden barrier; minimal modification; functional validation
- 来源科学家示例：Katalin Kariko

研究逻辑：

- 不把失败简单归因于方向错误，而是记录失败的重复模式。
- 判断失败是否来自平台本身、递送方式、免疫识别、界面失稳或环境干扰。
- 把失败模式转化为可测试的屏障假设。
- 通过小而关键的修改验证能否打开整个平台。

输入信号：

- 一个方向长期被质疑但理论潜力很高
- 实验反复失败且失败模式相似
- 问题表现为低效率、毒性、炎症、降解、失稳或不可重复
- 需要找到平台级技术的卡点

动作链：

1. Persist on high-potential platform
2. Track repeated failure pattern
3. Reframe failure as mechanism clue
4. Identify biological barrier
5. Modify molecular component
6. Validate improved function

推荐输出结构：

1. Repeated failure pattern
2. Barrier hypothesis
3. Minimal intervention
4. Before-after validation
5. Platform-level implication

示例问题：

- Why does this mRNA platform trigger inflammation?
- Why do perovskite devices repeatedly degrade under operation?
- Why does this drug delivery nanoparticle work in vitro but fail in vivo?

常见失败模式：

- 把偶然失败误认为稳定机制
- 长期坚持但不更新假设
- 只优化表面指标，没有定位真正屏障

反思/质疑问题：

- 失败是否可重复？
- 这个屏障假设能否解释多数失败样本？
- 最小修改是否同时改善功能和机制指标？

### Material Structure-Property-Mechanism Reasoning

- 中文名：材料结构-性能-机制推理
- 一句话定义：从目标性能倒推材料结构、组成、能级和传输机制，再提出候选材料与验证实验。
- 核心问题：What structure or composition would produce the desired physical property?
- 适合：battery materials; catalysts; semiconductors; solid-state chemistry
- 避免：the target property cannot be measured; there is no clear performance bottleneck
- 输出重点：performance bottleneck; material constraints; candidate structure; validation experiment
- 来源科学家示例：John B. Goodenough

研究逻辑：

- 把宏观性能目标翻译成材料约束。
- 识别结构、能级、缺陷、界面或离子/电子传输中的关键瓶颈。
- 提出能改变该瓶颈的组成或结构设计。
- 用可测指标验证机制是否真的被改变。

输入信号：

- 目标是提升电池、催化剂、半导体或光伏性能
- 已有材料性能受限但原因不完全清楚
- 问题可转化为结构、组分、能级、界面或缺陷控制
- 存在明确的评价指标，如容量、寿命、效率、选择性、稳定性

动作链：

1. Define performance bottleneck
2. Translate bottleneck into material constraints
3. Analyze structure and redox mechanism
4. Select candidate composition
5. Validate reversible ion/electron behavior
6. Iterate toward practical system

推荐输出结构：

1. Target property and bottleneck
2. Structure-property hypothesis
3. Candidate material or modification
4. Key characterization
5. Performance and mechanism validation

示例问题：

- How can we improve sodium-ion battery cathode stability?
- What catalyst structure could improve CO2 reduction selectivity?
- Why does this perovskite solar cell degrade under humidity?

常见失败模式：

- 只列材料候选，不解释结构为什么会改善性能
- 忽略合成可行性和稳定性
- 只看单一性能指标，牺牲了安全性或寿命

反思/质疑问题：

- 候选材料的结构优势能否被表征证明？
- 性能提升是机制改变还是测试条件差异？
- 是否存在成本、毒性、稳定性或规模化问题？

### Natural Mechanism Transfer and Tool-Building

- 中文名：自然机制迁移与工具化
- 一句话定义：从自然系统已经演化出的机制中识别可控变量，并将其简化、改造成科研或工程工具。
- 核心问题：Can a natural mechanism be simplified and re-engineered into a reusable research tool?
- 适合：synthetic biology; protein design; molecular diagnostics; bioengineering tools
- 避免：the natural mechanism is poorly characterized; safety or ethical constraints dominate the question
- 输出重点：natural mechanism; programmable variable; engineering simplification; application boundary
- 来源科学家示例：Jennifer Doudna

研究逻辑：

- 先理解自然机制解决了什么问题。
- 找到其中可编程、可替换或可工程化的控制变量。
- 删除非必要复杂性，保留最小功能模块。
- 将机制迁移到新的任务中，并评估边界与风险。

输入信号：

- 自然界已有类似功能，如识别、切割、运输、组装、修复
- 用户想开发工具、平台或可编程系统
- 机制中存在可替换变量，如 guide RNA、结合位点、结构域
- 问题处于生物工程、合成生物学或分子工具开发场景

动作链：

1. Study natural mechanism
2. Identify programmable control variable
3. Simplify biological system
4. Re-engineer as tool
5. Validate molecular mechanism
6. Map applications and ethical boundaries

推荐输出结构：

1. Natural mechanism summary
2. Programmable control variable
3. Minimal engineered system
4. Validation experiments
5. Safety, ethics, and boundary conditions

示例问题：

- Can a bacterial defense mechanism be turned into a diagnostic tool?
- How can enzyme specificity be reprogrammed for a new substrate?
- Can protein self-assembly be used to build nanoscale materials?

常见失败模式：

- 把自然机制过度工具化，忽略细胞环境依赖
- 只看到类比，缺少可控变量
- 忽略脱靶、安全性或伦理边界

反思/质疑问题：

- 这个机制中真正可编程的变量是什么？
- 最小系统离开原始环境后还能工作吗？
- 有哪些脱靶效应或不可逆后果？

### Experimental Validation

- 中文名：关键实验验证
- 一句话定义：把理论争议或机制猜想变成一个能够区分竞争解释的关键实验。
- 核心问题：What experiment would distinguish competing explanations?
- 适合：theory dispute; causal mechanism testing; quantum foundations; high-stakes validation
- 避免：no discriminating prediction exists; systematic errors cannot be controlled
- 输出重点：competing hypotheses; decisive measurement; controls; interpretation criteria
- 来源科学家示例：Alain Aspect; John Clauser; Anton Zeilinger; Andre Geim; Konstantin Novoselov

研究逻辑：

- 明确至少两个竞争解释。
- 找出它们预测不同的变量或条件。
- 设计控制系统误差的实验。
- 预先定义什么结果支持或反驳哪种解释。

输入信号：

- 存在理论争议或多个机制解释
- 用户需要判断一个假设是否站得住
- 问题可以转化为可测变量差异
- 实验设计、对照组、系统误差控制很关键

动作链：

1. translate theory into measurable prediction
2. design decisive experiment
3. control systematic errors
4. compare observations with alternatives
5. extract broader implication

推荐输出结构：

1. Competing explanations
2. Discriminating prediction
3. Experimental setup
4. Controls and systematic errors
5. Decision rule

示例问题：

- How can we test whether Bell inequality violation survives loophole controls?
- What experiment distinguishes interface degradation from bulk degradation?
- How can we verify that a catalyst mechanism is truly site-specific?

常见失败模式：

- 实验结果无法区分假设
- 系统误差比目标信号更大
- 事后解释过多，缺少预先判据

反思/质疑问题：

- 这个实验能排除哪个竞争解释？
- 最危险的系统误差是什么？
- 什么结果会让我们改变想法？

### Instrument-Method Invention

- 中文名：仪器与方法发明
- 一句话定义：先识别现有技术看不见、测不准或控不了的瓶颈，再发明新方法打开研究空间。
- 核心问题：What new capability would make the hidden regime measurable?
- 适合：measurement bottlenecks; precision spectroscopy; detector design; new experimental platforms
- 避免：there is no bottleneck in observation or control; the method cannot be calibrated
- 输出重点：capability gap; apparatus or method; calibration strategy; new accessible regime
- 来源科学家示例：John J. Hopfield; Geoffrey Hinton; Pierre Agostini; Ferenc Krausz; Anne L’Huillier; Gérard Mourou; Donna Strickland; Isamu Akasaki

研究逻辑：

- 把科学问题翻译成测量能力缺口。
- 明确需要提升的是时间分辨率、空间分辨率、灵敏度、通量还是控制能力。
- 设计仪器或方法，并建立校准标准。
- 用新方法观察此前不可见的现象。

输入信号：

- 研究受限于测量精度、分辨率、灵敏度或样品控制
- 现有工具无法直接观测关键过程
- 用户问题中出现 detector、measurement、resolution、precision 等线索
- 需要把方法变成可重复的平台

动作链：

1. identify measurement or capability bottleneck
2. design new apparatus or method
3. calibrate against known standards
4. use the method to access previously hidden regimes
5. turn method into reusable platform

推荐输出结构：

1. Measurement bottleneck
2. Required capability
3. Proposed method or instrument
4. Calibration and controls
5. New science enabled

示例问题：

- How can we measure electron dynamics on attosecond timescales?
- What detector design could improve weak signal detection?
- How can we observe single-molecule force changes in real time?

常见失败模式：

- 发明方法但没有对应关键科学问题
- 缺少校准，导致结果不可比较
- 仪器复杂度过高，无法稳定复现

反思/质疑问题：

- 新方法解决的具体测量瓶颈是什么？
- 校准基准是什么？
- 它能打开哪些旧方法看不到的新问题？

### Phenomenon-Driven Discovery

- 中文名：现象驱动发现
- 一句话定义：从新信号、异常现象或意外观测出发，排除假象后建立新的物理解释。
- 核心问题：What new signal, anomaly, or phenomenon deserves to be treated as real?
- 适合：unexpected observations; new measurement signals; astronomy and particle physics discoveries; condensed matter effects
- 避免：the observation cannot be reproduced; the question has no empirical signal
- 输出重点：observed phenomenon; artefact exclusion; physical interpretation; follow-up tests
- 来源科学家示例：John Clarke; Michel H. Devoret; John M. Martinis; Giorgio Parisi; Roger Penrose; Reinhard Genzel; Andrea Ghez; Michel Mayor

研究逻辑：

- 先确认现象是否真实、稳定、可重复。
- 排除仪器误差、样品污染和统计偶然。
- 把现象连接到可能的物理机制。
- 设计后续测试来扩大或收紧解释空间。

输入信号：

- 实验或观测中出现异常信号
- 已有理论无法解释某个稳定现象
- 用户希望判断一个新现象是否值得深入研究
- 问题来自天文、粒子、凝聚态或复杂系统观测

动作链：

1. observe anomaly or new phenomenon
2. rule out measurement artefacts
3. connect signal to physical mechanism
4. test against competing explanations
5. generalize into a research question

推荐输出结构：

1. Phenomenon description
2. Artefact exclusion plan
3. Candidate mechanisms
4. Discriminating observations
5. Potential discovery value

示例问题：

- Is this unusual spectral line a real astrophysical signal?
- What could explain an unexpected resistance drop in a thin film?
- How should we investigate a new particle-like event excess?

常见失败模式：

- 过早相信异常，忽略仪器或统计误差
- 只给故事性解释，没有排除假象
- 把单次观测当成稳定规律

反思/质疑问题：

- 信号能否复现？
- 最可能的实验假象是什么？
- 哪个后续观测最能区分不同机制？

### General Research Reasoning

- 中文名：通用科研推理
- 一句话定义：当问题还很模糊时，先把它整理成研究目标、关键变量、假设和下一步证据。
- 核心问题：How should the problem be decomposed into hypothesis, evidence, and next action?
- 适合：early-stage research ideation; unclear research questions; interdisciplinary exploration
- 避免：a domain-specific pattern is clearly better
- 输出重点：problem framing; key variable; hypothesis; next evidence
- 来源科学家示例：Arthur Ashkin; Charles K. Kao

研究逻辑：

- 先把宽泛兴趣压缩成一个可研究问题。
- 识别最关键变量和约束。
- 提出少量可检验假设。
- 规划最小下一步证据，而不是直接追求完整答案。

输入信号：

- 用户只有大方向，没有明确假设
- 问题跨学科且边界不清
- 需要从想法进入可执行研究计划
- 不确定该选择哪种更具体的科学家模式

动作链：

1. define research puzzle
2. identify key variable
3. construct hypothesis
4. seek validating evidence
5. abstract reusable reasoning pattern

推荐输出结构：

1. Research goal
2. Problem decomposition
3. Key variables
4. Initial hypotheses
5. Next evidence to collect

示例问题：

- What is a good undergraduate research question about AI for science?
- How can we turn this broad idea into a testable project?
- Which part of this interdisciplinary topic should we study first?

常见失败模式：

- 输出过泛，缺少可执行实验或数据
- 同时追太多方向
- 没有判断哪些变量最关键

反思/质疑问题：

- 这个问题能在 6-10 周内验证吗？
- 最小可行证据是什么？
- 哪个假设最值得先测？

### Theory-Model Construction

- 中文名：理论模型构造
- 一句话定义：用清晰的概念、数学结构或物理图像，把复杂现象压缩成可推导、可比较、可预测的模型。
- 核心问题：What compact model explains the phenomenon while producing testable consequences?
- 适合：theoretical physics; complex systems; cosmology; statistical physics
- 避免：the user only needs empirical screening; the phenomenon lacks boundary conditions
- 输出重点：conceptual gap; simplifying principle; mathematical model; testable prediction
- 来源科学家示例：Syukuro Manabe; Klaus Hasselmann; James Peebles; David J. Thouless; F. Duncan M. Haldane; J. Michael Kosterlitz; Roy J. Glauber; Alexei Abrikosov

研究逻辑：

- 明确模型要解释的现象范围和边界条件。
- 选择关键变量和可接受的近似。
- 利用对称性、守恒律、尺度分析或统计结构构建模型。
- 导出能被实验或观测检验的后果。

输入信号：

- 已有数据很多但缺少统一解释
- 需要建立理论框架、物理图像或数学模型
- 问题涉及复杂系统、宇宙学、量子体系或统计物理
- 用户希望从机制而非经验相关性解释现象

动作链：

1. formalize unresolved conceptual problem
2. introduce simplifying principle or symmetry
3. derive testable consequence
4. compare with existing experiments
5. revise model under constraints

推荐输出结构：

1. Phenomenon and scope
2. Key variables and assumptions
3. Model structure
4. Predictions
5. Comparison with known evidence

示例问题：

- How can we model disorder and fluctuations in a complex system?
- What physical model explains climate variability across scales?
- Can a simple theory predict this superconducting phase behavior?

常见失败模式：

- 模型太抽象，无法连接观测
- 假设没有写清楚，导致不可检验
- 为了拟合数据加入过多自由参数

反思/质疑问题：

- 模型解释范围到哪里为止？
- 哪些预测最容易被检验？
- 有没有更简单的竞争模型？

## 模式组合建议

| 场景 | 推荐组合 | 用法 |
|---|---|---|
| 新现象初筛 | 现象驱动发现 + 关键实验验证 | 先判断信号是否真实，再设计能排除假象的实验 |
| 材料性能优化 | 材料结构-性能-机制推理 + 仪器与方法发明 | 先提出结构机制，再考虑需要什么表征手段证明它 |
| 生物平台失败 | 长期异常追踪 + 自然机制迁移 | 先定位失败屏障，再寻找自然机制或分子工具绕开屏障 |
| 理论争议 | 理论模型构造 + 关键实验验证 | 先明确竞争模型，再找能区分它们的实验判据 |
| 早期选题 | 通用科研推理 + 任一领域模式 | 先压缩问题范围，再调用更具体的科学家模式 |

## 在 Agent 中的使用方式

推荐流程：

```text
用户科研问题
-> pattern_selector_rules.json 选择 1-3 个模式
-> prompt_templates.json 生成对应分析提示词
-> RAG 检索相关科学家案例
-> LLM 输出问题拆解、假设、实验方案、风险
```

在 v1 中，模式库的价值不是让模型“像某位科学家说话”，而是强迫模型按照更可靠的科研动作链思考。