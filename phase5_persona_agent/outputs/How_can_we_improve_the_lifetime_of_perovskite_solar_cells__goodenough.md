# ScientistMind Persona Agent v1

## Persona

- Mode: `goodenough`
- Scientist: John B. Goodenough
- 中文名：Goodenough 模式
- Thinking style: 材料结构-性能-机制推理

## Persona Reframe

Using John B. Goodenough's style, treat the problem as: Start from performance bottleneck, infer material constraints, then propose structural modifications and validation.

Guiding questions:
- Which structure controls the target property?
- What material constraint is currently limiting performance?
- How can the mechanism be verified experimentally?

## Base Problem Analysis

- Research problem: How can we improve the lifetime of perovskite solar cells?
- Detected domain: `solar_materials`
- Recommended patterns:
  - 材料结构-性能-机制推理 / Material Structure-Property-Mechanism Reasoning
  - 长期异常追踪与障碍清除 / Long-Term Anomaly Tracking and Barrier Removal

## Persona Hypotheses

### H1

- Hypothesis: Interface passivation can reduce defect-assisted ion migration and slow operational degradation.
- Persona adaptation: Generate hypotheses that connect material structure or composition to measurable performance.
- Persona question: Which structure controls the target property?
- Quality score: 4.55 / 5

### H2

- Hypothesis: Composition engineering can improve lattice stability under heat and illumination.
- Persona adaptation: Generate hypotheses that connect material structure or composition to measurable performance.
- Persona question: What material constraint is currently limiting performance?
- Quality score: 4.35 / 5

### H3

- Hypothesis: Encapsulation or transport-layer modification can block environmental degradation pathways.
- Persona adaptation: Generate hypotheses that connect material structure or composition to measurable performance.
- Persona question: How can the mechanism be verified experimentally?
- Quality score: 4.1 / 5

## Persona Experiments

### H1

- Experiment: Run accelerated aging under controlled humidity, heat, light, and bias conditions.
- Persona experiment bias: Prefer synthesis/characterization/performance loops with clear structure-property evidence.
- Extra control: Add structure-property characterization before and after performance testing.

### H2

- Experiment: Compare pristine and aged devices using PL, TRPL, XRD, impedance, and J-V hysteresis measurements.
- Persona experiment bias: Prefer synthesis/characterization/performance loops with clear structure-property evidence.
- Extra control: Add structure-property characterization before and after performance testing.

### H3

- Experiment: Test passivation or encapsulation variants against a common baseline device stack.
- Persona experiment bias: Prefer synthesis/characterization/performance loops with clear structure-property evidence.
- Extra control: Add structure-property characterization before and after performance testing.
