# ScientistMind-Agent 第五阶段：科学家 Persona / Mode

本阶段对应暑研第 6-8 周任务：加入科学家人格/思维风格切换。

## 目标

让同一个科研问题可以用不同科学家思维模式生成不同版本的研究计划。

```text
mode = feynman
mode = goodenough
mode = doudna
mode = kariko
mode = curie
mode = einstein
```

## 文件

- `personas.json`：科学家 persona 配置库。
- `auto_router.py`：自动检测研究课题性质，并选择合适的思维模式和 persona。
- `persona_agent.py`：单 persona 模式运行。
- `compare_personas.py`：对同一问题比较多个 persona。
- `evaluate_persona_agent.py`：检查 persona 模式是否生效。
- `evaluate_auto_router.py`：检查自动路由是否正确。
- `persona_check_notes.md`：persona 阶段检查记录。
- `outputs/`：保存报告。

## 运行

单模式：

```text
.\.venv\Scripts\python.exe phase5_persona_agent\persona_agent.py "How can we improve the lifetime of perovskite solar cells?" --mode goodenough --save
```

自动选择模式：

```text
.\.venv\Scripts\python.exe phase5_persona_agent\persona_agent.py "Why does this mRNA delivery platform repeatedly cause inflammation?" --save
```

只查看自动路由结果：

```text
.\.venv\Scripts\python.exe phase5_persona_agent\auto_router.py "How can we improve the lifetime of perovskite solar cells?"
```

比较多个模式：

```text
.\.venv\Scripts\python.exe phase5_persona_agent\compare_personas.py "How can we improve the lifetime of perovskite solar cells?" --save
```

检查：

```text
.\.venv\Scripts\python.exe phase5_persona_agent\evaluate_persona_agent.py
```

## 当前实现

每个 persona 会影响：

1. 问题重构
2. 引导问题
3. 假设解释
4. 实验偏好
5. 额外控制实验
6. LLM prompt

这一步让 ScientistMind-Agent 从“科研辅助 Agent”升级为“Scientist Persona Agent”。

## 检查结果

当前自动评测：

```text
Total: 5
Passed: 5
Failed: 0
```

详见 `persona_check_notes.md`。
