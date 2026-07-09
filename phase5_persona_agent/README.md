# ScientistMind-Agent 第五阶段：科学家 Persona / Mode

本阶段对应暑研第 6-8 周任务：加入科学家 Persona / 思维风格切换，并根据研究问题自动路由到合适的思维模式。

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

## 当前自动路由能力

`auto_router.py` 会结合：

- 研究问题类型关键词
- `phase2_thinking_patterns/select_pattern.py`
- Scientist Agent 的领域检测
- Persona 优先级

来输出：

- `selected_persona_id`
- `selected_thinking_patterns`
- `merged_pattern_ids`
- `routing_explanation`

数据库扩展后，自动路由新增支持：

- 传统知识 / 历史经验转译，例如青蒿素、草药、疟疾、天然产物
- 信号追踪 / 微量成分分离，例如活性成分、杂质、未知成分、放射性
- 复杂表型 / 遗传模式追踪，例如表型、染色体、转座子
- 结构化偶然发现，例如污染、霉菌、青霉素、抑菌
- 分子片段 / 序列重构，例如蛋白序列、片段、胰岛素
- 间接测量 / 结构反推，例如 X-ray、衍射、晶体、结构解析

## 运行

推荐从项目根目录使用虚拟环境运行。

单模式：

```powershell
.\.venv\Scripts\python.exe phase5_persona_agent\persona_agent.py "How can we improve the lifetime of perovskite solar cells?" --mode goodenough --save
```

自动选择模式：

```powershell
.\.venv\Scripts\python.exe phase5_persona_agent\persona_agent.py "Why does this mRNA delivery platform repeatedly cause inflammation?" --save
```

只查看自动路由结果：

```powershell
.\.venv\Scripts\python.exe phase5_persona_agent\auto_router.py "How can we improve the lifetime of perovskite solar cells?"
```

新增方向示例：

```powershell
.\.venv\Scripts\python.exe phase5_persona_agent\auto_router.py "How can we isolate the active compound from a traditional herb against malaria?"
.\.venv\Scripts\python.exe phase5_persona_agent\auto_router.py "Why did a contaminated culture inhibit nearby bacterial growth?"
.\.venv\Scripts\python.exe phase5_persona_agent\auto_router.py "How can we infer a protein sequence from fragments?"
```

比较多个模式：

```powershell
.\.venv\Scripts\python.exe phase5_persona_agent\compare_personas.py "How can we improve the lifetime of perovskite solar cells?" --save
```

检查：

```powershell
.\.venv\Scripts\python.exe phase5_persona_agent\evaluate_persona_agent.py
.\.venv\Scripts\python.exe phase5_persona_agent\evaluate_auto_router.py
```

## 当前实现

每个 persona 会影响：

1. 问题重构
2. 引导问题
3. 假设解释
4. 实验偏好
5. 额外控制实验
6. LLM prompt

自动路由层负责把用户问题连接到第二阶段的 15 个思维模式。这样 ScientistMind-Agent 不只是“选择人物语气”，而是根据课题类型选择研究动作链。

## 修改数据后的注意事项

如果运行了：

```powershell
.\.venv\Scripts\python.exe tools\expand_scientistmind_database.py
```

或手动修改了 `auto_router.py` / 第二阶段 JSON，请重启正在运行的 Streamlit 网站，避免缓存显示旧路由结果。
