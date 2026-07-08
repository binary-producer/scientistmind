import json
import pathlib
from collections import Counter, defaultdict


ROOT = pathlib.Path(__file__).resolve().parents[1]
PHASE1 = ROOT / "phase1_scientist_thinking"
OUT = ROOT / "phase2_thinking_patterns"


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


DETAILED_PATTERN_OVERRIDES = {
    "First-principles model reconstruction": {
        "id": "first_principles_model_reconstruction",
        "display_name": "First-Principles Model Reconstruction",
        "chinese_name": "第一性原理与模型重构",
        "one_sentence_definition": "把复杂问题拆回最基本的物理量、约束和假设，再重建一个更简洁的解释模型。",
        "core_question": "Which assumption is making the problem unnecessarily complex or inconsistent?",
        "research_logic": [
            "先找出理论或解释中的矛盾点，而不是急着增加参数。",
            "区分真正必要的实体和只是历史遗留下来的表述方式。",
            "用更少的变量重建模型，并要求它仍能解释已知事实。",
            "最后把新模型变成可检验预测，而不是停留在漂亮直觉。"
        ],
        "input_signals": [
            "现有模型很复杂但解释力有限",
            "不同理论之间存在概念冲突",
            "研究者怀疑某个常用假设并非必要",
            "问题中出现无穷大、不自洽或边界条件混乱"
        ],
        "best_for": [
            "theoretical puzzles",
            "model simplification",
            "conceptual contradictions",
            "mechanism clarification",
        ],
        "avoid_when": [
            "the user mainly needs literature coverage",
            "the question is purely engineering implementation",
        ],
        "output_focus": [
            "hidden assumptions",
            "simplified model",
            "testable implications",
            "known constraints",
        ],
        "output_schema": [
            "Problem restatement from first principles",
            "Hidden assumptions to challenge",
            "Minimal model",
            "Predictions or constraints",
            "What would falsify this model"
        ],
        "example_questions": [
            "Can dark matter alternatives be reframed by modifying gravity assumptions?",
            "What is the simplest model explaining anomalous transport in this material?",
            "Which assumption makes this biological mechanism look more complex than it is?"
        ],
        "failure_modes": [
            "过度简化，忽略真实系统中的关键变量",
            "把数学优雅误认为实验正确",
            "质疑假设后没有给出可检验替代模型"
        ],
        "critique_questions": [
            "这个模型删掉的变量真的不重要吗？",
            "它是否能解释已有反例？",
            "有没有一个实验能把它和旧模型区分开？"
        ],
    },
    "Material structure-property-mechanism reasoning": {
        "id": "material_structure_property_mechanism",
        "display_name": "Material Structure-Property-Mechanism Reasoning",
        "chinese_name": "材料结构-性能-机制推理",
        "one_sentence_definition": "从目标性能倒推材料结构、组成、能级和传输机制，再提出候选材料与验证实验。",
        "core_question": "What structure or composition would produce the desired physical property?",
        "research_logic": [
            "把宏观性能目标翻译成材料约束。",
            "识别结构、能级、缺陷、界面或离子/电子传输中的关键瓶颈。",
            "提出能改变该瓶颈的组成或结构设计。",
            "用可测指标验证机制是否真的被改变。"
        ],
        "input_signals": [
            "目标是提升电池、催化剂、半导体或光伏性能",
            "已有材料性能受限但原因不完全清楚",
            "问题可转化为结构、组分、能级、界面或缺陷控制",
            "存在明确的评价指标，如容量、寿命、效率、选择性、稳定性"
        ],
        "best_for": [
            "battery materials",
            "catalysts",
            "semiconductors",
            "solid-state chemistry",
        ],
        "avoid_when": [
            "the target property cannot be measured",
            "there is no clear performance bottleneck",
        ],
        "output_focus": [
            "performance bottleneck",
            "material constraints",
            "candidate structure",
            "validation experiment",
        ],
        "output_schema": [
            "Target property and bottleneck",
            "Structure-property hypothesis",
            "Candidate material or modification",
            "Key characterization",
            "Performance and mechanism validation"
        ],
        "example_questions": [
            "How can we improve sodium-ion battery cathode stability?",
            "What catalyst structure could improve CO2 reduction selectivity?",
            "Why does this perovskite solar cell degrade under humidity?"
        ],
        "failure_modes": [
            "只列材料候选，不解释结构为什么会改善性能",
            "忽略合成可行性和稳定性",
            "只看单一性能指标，牺牲了安全性或寿命"
        ],
        "critique_questions": [
            "候选材料的结构优势能否被表征证明？",
            "性能提升是机制改变还是测试条件差异？",
            "是否存在成本、毒性、稳定性或规模化问题？"
        ],
    },
    "Natural mechanism transfer and tool-building": {
        "id": "natural_mechanism_transfer_tool_building",
        "display_name": "Natural Mechanism Transfer and Tool-Building",
        "chinese_name": "自然机制迁移与工具化",
        "one_sentence_definition": "从自然系统已经演化出的机制中识别可控变量，并将其简化、改造成科研或工程工具。",
        "core_question": "Can a natural mechanism be simplified and re-engineered into a reusable research tool?",
        "research_logic": [
            "先理解自然机制解决了什么问题。",
            "找到其中可编程、可替换或可工程化的控制变量。",
            "删除非必要复杂性，保留最小功能模块。",
            "将机制迁移到新的任务中，并评估边界与风险。"
        ],
        "input_signals": [
            "自然界已有类似功能，如识别、切割、运输、组装、修复",
            "用户想开发工具、平台或可编程系统",
            "机制中存在可替换变量，如 guide RNA、结合位点、结构域",
            "问题处于生物工程、合成生物学或分子工具开发场景"
        ],
        "best_for": [
            "synthetic biology",
            "protein design",
            "molecular diagnostics",
            "bioengineering tools",
        ],
        "avoid_when": [
            "the natural mechanism is poorly characterized",
            "safety or ethical constraints dominate the question",
        ],
        "output_focus": [
            "natural mechanism",
            "programmable variable",
            "engineering simplification",
            "application boundary",
        ],
        "output_schema": [
            "Natural mechanism summary",
            "Programmable control variable",
            "Minimal engineered system",
            "Validation experiments",
            "Safety, ethics, and boundary conditions"
        ],
        "example_questions": [
            "Can a bacterial defense mechanism be turned into a diagnostic tool?",
            "How can enzyme specificity be reprogrammed for a new substrate?",
            "Can protein self-assembly be used to build nanoscale materials?"
        ],
        "failure_modes": [
            "把自然机制过度工具化，忽略细胞环境依赖",
            "只看到类比，缺少可控变量",
            "忽略脱靶、安全性或伦理边界"
        ],
        "critique_questions": [
            "这个机制中真正可编程的变量是什么？",
            "最小系统离开原始环境后还能工作吗？",
            "有哪些脱靶效应或不可逆后果？"
        ],
    },
    "Long-term anomaly tracking and barrier removal": {
        "id": "long_term_anomaly_tracking",
        "display_name": "Long-Term Anomaly Tracking and Barrier Removal",
        "chinese_name": "长期异常追踪与障碍清除",
        "one_sentence_definition": "把反复失败视为机制线索，定位阻碍平台成功的关键屏障，并通过最小修改解除它。",
        "core_question": "What repeated failure pattern is actually pointing to the key mechanism?",
        "research_logic": [
            "不把失败简单归因于方向错误，而是记录失败的重复模式。",
            "判断失败是否来自平台本身、递送方式、免疫识别、界面失稳或环境干扰。",
            "把失败模式转化为可测试的屏障假设。",
            "通过小而关键的修改验证能否打开整个平台。"
        ],
        "input_signals": [
            "一个方向长期被质疑但理论潜力很高",
            "实验反复失败且失败模式相似",
            "问题表现为低效率、毒性、炎症、降解、失稳或不可重复",
            "需要找到平台级技术的卡点"
        ],
        "best_for": [
            "platform technologies",
            "drug delivery",
            "RNA therapeutics",
            "failure analysis",
        ],
        "avoid_when": [
            "failures are random and not reproducible",
            "there is no plausible high-value platform",
        ],
        "output_focus": [
            "failure pattern",
            "hidden barrier",
            "minimal modification",
            "functional validation",
        ],
        "output_schema": [
            "Repeated failure pattern",
            "Barrier hypothesis",
            "Minimal intervention",
            "Before-after validation",
            "Platform-level implication"
        ],
        "example_questions": [
            "Why does this mRNA platform trigger inflammation?",
            "Why do perovskite devices repeatedly degrade under operation?",
            "Why does this drug delivery nanoparticle work in vitro but fail in vivo?"
        ],
        "failure_modes": [
            "把偶然失败误认为稳定机制",
            "长期坚持但不更新假设",
            "只优化表面指标，没有定位真正屏障"
        ],
        "critique_questions": [
            "失败是否可重复？",
            "这个屏障假设能否解释多数失败样本？",
            "最小修改是否同时改善功能和机制指标？"
        ],
    },
}


BROAD_PATTERN_DEFINITIONS = {
    "phenomenon-driven discovery": {
        "id": "phenomenon_driven_discovery",
        "display_name": "Phenomenon-Driven Discovery",
        "chinese_name": "现象驱动发现",
        "one_sentence_definition": "从新信号、异常现象或意外观测出发，排除假象后建立新的物理解释。",
        "core_question": "What new signal, anomaly, or phenomenon deserves to be treated as real?",
        "research_logic": [
            "先确认现象是否真实、稳定、可重复。",
            "排除仪器误差、样品污染和统计偶然。",
            "把现象连接到可能的物理机制。",
            "设计后续测试来扩大或收紧解释空间。"
        ],
        "input_signals": [
            "实验或观测中出现异常信号",
            "已有理论无法解释某个稳定现象",
            "用户希望判断一个新现象是否值得深入研究",
            "问题来自天文、粒子、凝聚态或复杂系统观测"
        ],
        "best_for": [
            "unexpected observations",
            "new measurement signals",
            "astronomy and particle physics discoveries",
            "condensed matter effects",
        ],
        "avoid_when": [
            "the observation cannot be reproduced",
            "the question has no empirical signal",
        ],
        "output_focus": [
            "observed phenomenon",
            "artefact exclusion",
            "physical interpretation",
            "follow-up tests",
        ],
        "output_schema": [
            "Phenomenon description",
            "Artefact exclusion plan",
            "Candidate mechanisms",
            "Discriminating observations",
            "Potential discovery value"
        ],
        "example_questions": [
            "Is this unusual spectral line a real astrophysical signal?",
            "What could explain an unexpected resistance drop in a thin film?",
            "How should we investigate a new particle-like event excess?"
        ],
        "failure_modes": [
            "过早相信异常，忽略仪器或统计误差",
            "只给故事性解释，没有排除假象",
            "把单次观测当成稳定规律"
        ],
        "critique_questions": [
            "信号能否复现？",
            "最可能的实验假象是什么？",
            "哪个后续观测最能区分不同机制？"
        ],
    },
    "instrument-method invention": {
        "id": "instrument_method_invention",
        "display_name": "Instrument-Method Invention",
        "chinese_name": "仪器与方法发明",
        "one_sentence_definition": "先识别现有技术看不见、测不准或控不了的瓶颈，再发明新方法打开研究空间。",
        "core_question": "What new capability would make the hidden regime measurable?",
        "research_logic": [
            "把科学问题翻译成测量能力缺口。",
            "明确需要提升的是时间分辨率、空间分辨率、灵敏度、通量还是控制能力。",
            "设计仪器或方法，并建立校准标准。",
            "用新方法观察此前不可见的现象。"
        ],
        "input_signals": [
            "研究受限于测量精度、分辨率、灵敏度或样品控制",
            "现有工具无法直接观测关键过程",
            "用户问题中出现 detector、measurement、resolution、precision 等线索",
            "需要把方法变成可重复的平台"
        ],
        "best_for": [
            "measurement bottlenecks",
            "precision spectroscopy",
            "detector design",
            "new experimental platforms",
        ],
        "avoid_when": [
            "there is no bottleneck in observation or control",
            "the method cannot be calibrated",
        ],
        "output_focus": [
            "capability gap",
            "apparatus or method",
            "calibration strategy",
            "new accessible regime",
        ],
        "output_schema": [
            "Measurement bottleneck",
            "Required capability",
            "Proposed method or instrument",
            "Calibration and controls",
            "New science enabled"
        ],
        "example_questions": [
            "How can we measure electron dynamics on attosecond timescales?",
            "What detector design could improve weak signal detection?",
            "How can we observe single-molecule force changes in real time?"
        ],
        "failure_modes": [
            "发明方法但没有对应关键科学问题",
            "缺少校准，导致结果不可比较",
            "仪器复杂度过高，无法稳定复现"
        ],
        "critique_questions": [
            "新方法解决的具体测量瓶颈是什么？",
            "校准基准是什么？",
            "它能打开哪些旧方法看不到的新问题？"
        ],
    },
    "theory-model construction": {
        "id": "theory_model_construction",
        "display_name": "Theory-Model Construction",
        "chinese_name": "理论模型构造",
        "one_sentence_definition": "用清晰的概念、数学结构或物理图像，把复杂现象压缩成可推导、可比较、可预测的模型。",
        "core_question": "What compact model explains the phenomenon while producing testable consequences?",
        "research_logic": [
            "明确模型要解释的现象范围和边界条件。",
            "选择关键变量和可接受的近似。",
            "利用对称性、守恒律、尺度分析或统计结构构建模型。",
            "导出能被实验或观测检验的后果。"
        ],
        "input_signals": [
            "已有数据很多但缺少统一解释",
            "需要建立理论框架、物理图像或数学模型",
            "问题涉及复杂系统、宇宙学、量子体系或统计物理",
            "用户希望从机制而非经验相关性解释现象"
        ],
        "best_for": [
            "theoretical physics",
            "complex systems",
            "cosmology",
            "statistical physics",
        ],
        "avoid_when": [
            "the user only needs empirical screening",
            "the phenomenon lacks boundary conditions",
        ],
        "output_focus": [
            "conceptual gap",
            "simplifying principle",
            "mathematical model",
            "testable prediction",
        ],
        "output_schema": [
            "Phenomenon and scope",
            "Key variables and assumptions",
            "Model structure",
            "Predictions",
            "Comparison with known evidence"
        ],
        "example_questions": [
            "How can we model disorder and fluctuations in a complex system?",
            "What physical model explains climate variability across scales?",
            "Can a simple theory predict this superconducting phase behavior?"
        ],
        "failure_modes": [
            "模型太抽象，无法连接观测",
            "假设没有写清楚，导致不可检验",
            "为了拟合数据加入过多自由参数"
        ],
        "critique_questions": [
            "模型解释范围到哪里为止？",
            "哪些预测最容易被检验？",
            "有没有更简单的竞争模型？"
        ],
    },
    "experimental validation": {
        "id": "experimental_validation",
        "display_name": "Experimental Validation",
        "chinese_name": "关键实验验证",
        "one_sentence_definition": "把理论争议或机制猜想变成一个能够区分竞争解释的关键实验。",
        "core_question": "What experiment would distinguish competing explanations?",
        "research_logic": [
            "明确至少两个竞争解释。",
            "找出它们预测不同的变量或条件。",
            "设计控制系统误差的实验。",
            "预先定义什么结果支持或反驳哪种解释。"
        ],
        "input_signals": [
            "存在理论争议或多个机制解释",
            "用户需要判断一个假设是否站得住",
            "问题可以转化为可测变量差异",
            "实验设计、对照组、系统误差控制很关键"
        ],
        "best_for": [
            "theory dispute",
            "causal mechanism testing",
            "quantum foundations",
            "high-stakes validation",
        ],
        "avoid_when": [
            "no discriminating prediction exists",
            "systematic errors cannot be controlled",
        ],
        "output_focus": [
            "competing hypotheses",
            "decisive measurement",
            "controls",
            "interpretation criteria",
        ],
        "output_schema": [
            "Competing explanations",
            "Discriminating prediction",
            "Experimental setup",
            "Controls and systematic errors",
            "Decision rule"
        ],
        "example_questions": [
            "How can we test whether Bell inequality violation survives loophole controls?",
            "What experiment distinguishes interface degradation from bulk degradation?",
            "How can we verify that a catalyst mechanism is truly site-specific?"
        ],
        "failure_modes": [
            "实验结果无法区分假设",
            "系统误差比目标信号更大",
            "事后解释过多，缺少预先判据"
        ],
        "critique_questions": [
            "这个实验能排除哪个竞争解释？",
            "最危险的系统误差是什么？",
            "什么结果会让我们改变想法？"
        ],
    },
    "research reasoning case": {
        "id": "research_reasoning_case",
        "display_name": "General Research Reasoning",
        "chinese_name": "通用科研推理",
        "one_sentence_definition": "当问题还很模糊时，先把它整理成研究目标、关键变量、假设和下一步证据。",
        "core_question": "How should the problem be decomposed into hypothesis, evidence, and next action?",
        "research_logic": [
            "先把宽泛兴趣压缩成一个可研究问题。",
            "识别最关键变量和约束。",
            "提出少量可检验假设。",
            "规划最小下一步证据，而不是直接追求完整答案。"
        ],
        "input_signals": [
            "用户只有大方向，没有明确假设",
            "问题跨学科且边界不清",
            "需要从想法进入可执行研究计划",
            "不确定该选择哪种更具体的科学家模式"
        ],
        "best_for": [
            "early-stage research ideation",
            "unclear research questions",
            "interdisciplinary exploration",
        ],
        "avoid_when": [
            "a domain-specific pattern is clearly better",
        ],
        "output_focus": [
            "problem framing",
            "key variable",
            "hypothesis",
            "next evidence",
        ],
        "output_schema": [
            "Research goal",
            "Problem decomposition",
            "Key variables",
            "Initial hypotheses",
            "Next evidence to collect"
        ],
        "example_questions": [
            "What is a good undergraduate research question about AI for science?",
            "How can we turn this broad idea into a testable project?",
            "Which part of this interdisciplinary topic should we study first?"
        ],
        "failure_modes": [
            "输出过泛，缺少可执行实验或数据",
            "同时追太多方向",
            "没有判断哪些变量最关键"
        ],
        "critique_questions": [
            "这个问题能在 6-10 周内验证吗？",
            "最小可行证据是什么？",
            "哪个假设最值得先测？"
        ],
    },
}


def build_patterns():
    scientist_cases = load_json(PHASE1 / "scientist_cases.json")
    physics_cases = load_json(PHASE1 / "physics_nobel_60_reading_index.json")

    patterns = []

    for case in scientist_cases:
        name = case["thinking_pattern_name"]
        base = dict(DETAILED_PATTERN_OVERRIDES[name])
        base.update(
            {
                "source_level": "deep_case",
                "source_scientists": [case["scientist"]],
                "source_case_ids": [case["id"]],
                "pattern_steps": case["agent_template"],
                "example_discovery": case["main_discovery"],
                "source_urls": case["sources"],
            }
        )
        patterns.append(base)

    grouped = defaultdict(list)
    for row in physics_cases:
        grouped[row["broad_thinking_pattern"]].append(row)

    for pattern_name, rows in grouped.items():
        definition = dict(BROAD_PATTERN_DEFINITIONS[pattern_name])
        examples = rows[:8]
        definition.update(
            {
                "source_level": "physics_60_index",
                "source_scientists": [r["name"] for r in examples],
                "source_case_ids": [r["id"] for r in examples],
                "pattern_steps": rows[0]["agent_template_seed"],
                "example_discovery": examples[0]["official_motivation"],
                "source_urls": [examples[0]["official_resources"]["prize_summary"]],
                "support_count": len(rows),
            }
        )
        patterns.append(definition)

    return sorted(patterns, key=lambda p: (p["source_level"], p["id"]))


def build_selector(patterns):
    return {
        "selector_version": "0.1",
        "purpose": "Choose one or more scientist thinking patterns for a research problem.",
        "selection_rules": [
            {
                "if_problem_contains": ["assumption", "theory", "contradiction", "model", "mechanism"],
                "prefer_patterns": [
                    "first_principles_model_reconstruction",
                    "theory_model_construction",
                ],
            },
            {
                "if_problem_contains": [
                    "battery",
                    "catalyst",
                    "material",
                    "semiconductor",
                    "electrode",
                    "solar",
                    "photovoltaic",
                    "perovskite",
                ],
                "prefer_patterns": ["material_structure_property_mechanism"],
            },
            {
                "if_problem_contains": ["protein", "gene", "RNA", "enzyme", "biological mechanism"],
                "prefer_patterns": [
                    "natural_mechanism_transfer_tool_building",
                    "long_term_anomaly_tracking",
                ],
            },
            {
                "if_problem_contains": [
                    "failure",
                    "unstable",
                    "low efficiency",
                    "degradation",
                    "inflammation",
                    "lifetime",
                    "stability",
                    "degrade",
                ],
                "prefer_patterns": ["long_term_anomaly_tracking"],
            },
            {
                "if_problem_contains": ["measurement", "detector", "resolution", "precision", "observe"],
                "prefer_patterns": [
                    "instrument_method_invention",
                    "experimental_validation",
                ],
            },
            {
                "if_problem_contains": ["anomaly", "unexpected", "signal", "discovery", "new phenomenon"],
                "prefer_patterns": ["phenomenon_driven_discovery"],
            },
        ],
        "fallback_patterns": ["general_research_reasoning", "theory_model_construction"],
        "multi_pattern_strategy": {
            "early_stage": "Use 2-3 patterns to generate diverse hypotheses.",
            "focused_stage": "Use 1 dominant pattern and 1 critique pattern.",
            "evaluation_stage": "Use experimental_validation to convert ideas into tests.",
        },
        "available_pattern_ids": [p["id"] for p in patterns],
    }


def build_prompt_templates(patterns):
    templates = []
    for pattern in patterns:
        templates.append(
            {
                "pattern_id": pattern["id"],
                "system_role": f"You are a research ideation assistant using the {pattern['display_name']} pattern.",
                "prompt_template": (
                    "Research problem: {research_problem}\n\n"
                    f"Use this thinking pattern: {pattern['display_name']} ({pattern['chinese_name']}).\n"
                    f"Definition: {pattern['one_sentence_definition']}\n"
                    f"Core question: {pattern['core_question']}\n\n"
                    "Reasoning logic:\n"
                    + "\n".join(f"- {item}" for item in pattern["research_logic"])
                    + "\n\n"
                    "Follow these steps:\n"
                    + "\n".join(f"{i+1}. {step}" for i, step in enumerate(pattern["pattern_steps"]))
                    + "\n\nReturn:\n"
                    + "\n".join(f"{i+1}. {item}" for i, item in enumerate(pattern["output_schema"]))
                    + "\n"
                    f"{len(pattern['output_schema']) + 1}. Risks and failure modes\n"
                    f"{len(pattern['output_schema']) + 2}. One sentence explaining how this pattern shaped the answer\n"
                ),
            }
        )
    return templates


def write_markdown(patterns):
    lines = [
        "# ScientistMind 思维模式库 v0.1",
        "",
        "本文件由第一阶段案例库生成，用于第二阶段：建立可被 Agent 调用的科学家思维模板。",
        "",
        "## 什么是“思维模式”",
        "",
        "这里的“科学家思维模式”不是模仿某位科学家的语气或人格，而是从真实科研案例中抽取出来的研究动作链。",
        "",
        "一个模式通常包含：",
        "",
        "1. 它适合处理什么类型的问题",
        "2. 它默认先问什么核心问题",
        "3. 它如何把模糊问题变成假设",
        "4. 它如何要求证据或实验验证",
        "5. 它容易犯什么错误",
        "",
        "因此，ScientistMind-Agent 调用的不是“名人风格”，而是“问题处理策略”。",
        "",
        "## 模式总览",
        "",
        "| ID | 中文名 | 一句话定义 | 适合问题 |",
        "|---|---|---|---|",
    ]
    for p in patterns:
        lines.append(
            f"| `{p['id']}` | {p['chinese_name']} | {p['one_sentence_definition']} | {'; '.join(p['best_for'][:3])} |"
        )

    lines.append("")
    lines.append("## 详细模板")
    for p in patterns:
        lines.extend(
            [
                "",
                f"### {p['display_name']}",
                "",
                f"- 中文名：{p['chinese_name']}",
                f"- 一句话定义：{p['one_sentence_definition']}",
                f"- 核心问题：{p['core_question']}",
                f"- 适合：{'; '.join(p['best_for'])}",
                f"- 避免：{'; '.join(p['avoid_when'])}",
                f"- 输出重点：{'; '.join(p['output_focus'])}",
                f"- 来源科学家示例：{'; '.join(p['source_scientists'])}",
                "",
                "研究逻辑：",
                "",
            ]
        )
        for item in p["research_logic"]:
            lines.append(f"- {item}")
        lines.extend(
            [
                "",
                "输入信号：",
                "",
            ]
        )
        for item in p["input_signals"]:
            lines.append(f"- {item}")
        lines.extend(
            [
                "",
                "动作链：",
                "",
            ]
        )
        for i, step in enumerate(p["pattern_steps"], 1):
            lines.append(f"{i}. {step}")
        lines.extend(
            [
                "",
                "推荐输出结构：",
                "",
            ]
        )
        for i, item in enumerate(p["output_schema"], 1):
            lines.append(f"{i}. {item}")
        lines.extend(
            [
                "",
                "示例问题：",
                "",
            ]
        )
        for item in p["example_questions"]:
            lines.append(f"- {item}")
        lines.extend(
            [
                "",
                "常见失败模式：",
                "",
            ]
        )
        for item in p["failure_modes"]:
            lines.append(f"- {item}")
        lines.extend(
            [
                "",
                "反思/质疑问题：",
                "",
            ]
        )
        for item in p["critique_questions"]:
            lines.append(f"- {item}")

    lines.extend(
        [
            "",
            "## 模式组合建议",
            "",
            "| 场景 | 推荐组合 | 用法 |",
            "|---|---|---|",
            "| 新现象初筛 | 现象驱动发现 + 关键实验验证 | 先判断信号是否真实，再设计能排除假象的实验 |",
            "| 材料性能优化 | 材料结构-性能-机制推理 + 仪器与方法发明 | 先提出结构机制，再考虑需要什么表征手段证明它 |",
            "| 生物平台失败 | 长期异常追踪 + 自然机制迁移 | 先定位失败屏障，再寻找自然机制或分子工具绕开屏障 |",
            "| 理论争议 | 理论模型构造 + 关键实验验证 | 先明确竞争模型，再找能区分它们的实验判据 |",
            "| 早期选题 | 通用科研推理 + 任一领域模式 | 先压缩问题范围，再调用更具体的科学家模式 |",
            "",
            "## 在 Agent 中的使用方式",
            "",
            "推荐流程：",
            "",
            "```text",
            "用户科研问题",
            "-> pattern_selector_rules.json 选择 1-3 个模式",
            "-> prompt_templates.json 生成对应分析提示词",
            "-> RAG 检索相关科学家案例",
            "-> LLM 输出问题拆解、假设、实验方案、风险",
            "```",
            "",
            "在 v1 中，模式库的价值不是让模型“像某位科学家说话”，而是强迫模型按照更可靠的科研动作链思考。",
        ]
    )
    (OUT / "thinking_patterns.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    OUT.mkdir(exist_ok=True)
    patterns = build_patterns()
    write_json(OUT / "thinking_patterns.json", patterns)
    write_json(OUT / "pattern_selector_rules.json", build_selector(patterns))
    write_json(OUT / "prompt_templates.json", build_prompt_templates(patterns))
    write_markdown(patterns)
    print(f"Generated {len(patterns)} thinking patterns.")


if __name__ == "__main__":
    main()
