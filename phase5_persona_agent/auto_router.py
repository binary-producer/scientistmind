import argparse
import json
import pathlib
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]
PHASE2 = ROOT / "phase2_thinking_patterns"
PHASE4 = ROOT / "phase4_scientist_agent"
BASE = pathlib.Path(__file__).resolve().parent

sys.path.insert(0, str(PHASE2))
sys.path.insert(0, str(PHASE4))

from select_pattern import select_patterns  # noqa: E402
from scientist_agent import detect_domain  # noqa: E402


RESEARCH_NATURES = [
    {
        "id": "general_research_planning",
        "label": "通用科研规划型",
        "keywords": ["undergraduate", "researchers", "generate", "testable scientific hypotheses", "research question", "hypothesis quality", "ai help", "科研方向", "研究方向", "本科", "假设生成"],
        "recommended_persona": "feynman",
        "recommended_patterns": ["research_reasoning_case", "first_principles_model_reconstruction"],
        "reason": "这类问题主要是把宽泛目标转化为可评估、可执行、可比较的科研流程。"
    },
    {
        "id": "material_performance_optimization",
        "label": "材料性能优化型",
        "keywords": ["battery", "cathode", "anode", "material", "perovskite", "solar", "photovoltaic", "catalyst", "catalysis", "co2 reduction", "selectivity", "semiconductor", "electrode", "stability", "lifetime", "电池", "锂", "锂金属", "枝晶", "钙钛矿", "太阳能", "光伏", "寿命", "湿度", "催化剂", "选择性"],
        "recommended_persona": "goodenough",
        "recommended_patterns": ["material_structure_property_mechanism", "long_term_anomaly_tracking"],
        "reason": "这类问题通常要把宏观性能目标翻译成结构、组分、界面、缺陷或传输机制。"
    },
    {
        "id": "platform_failure_analysis",
        "label": "平台失败/异常追踪型",
        "keywords": ["failure", "fails", "repeatedly", "degradation", "unstable", "low efficiency", "inflammation", "toxicity", "delivery", "barrier", "失败", "总是", "反复", "炎症", "表达很低", "递送", "障碍"],
        "recommended_persona": "kariko",
        "recommended_patterns": ["long_term_anomaly_tracking", "experimental_validation"],
        "reason": "这类问题的关键不是马上优化，而是把反复失败转化为可测试的机制线索。"
    },
    {
        "id": "bio_tool_engineering",
        "label": "生物机制工具化型",
        "keywords": ["crispr", "cas9", "gene", "protein", "enzyme", "rna", "mrna", "programmable", "bacterial immune", "diagnostic", "editing", "基因", "蛋白", "酶", "可编程"],
        "recommended_persona": "doudna",
        "recommended_patterns": ["natural_mechanism_transfer_tool_building", "experimental_validation"],
        "reason": "这类问题要从自然机制中找到可编程变量，并转化为可控工具。"
    },
    {
        "id": "measurement_method_invention",
        "label": "测量/仪器方法发明型",
        "keywords": ["detector", "measurement", "observe", "signal", "precision", "resolution", "sensitivity", "gravitational", "noise", "calibration"],
        "recommended_persona": "curie",
        "recommended_patterns": ["instrument_method_invention", "phenomenon_driven_discovery", "experimental_validation"],
        "reason": "这类问题首先要判断缺失的测量能力，并控制背景、噪声和系统误差。"
    },
    {
        "id": "theory_model_reconstruction",
        "label": "理论模型重构型",
        "keywords": ["theory", "model", "assumption", "principle", "contradiction", "simpler", "quantum", "disorder", "fluctuation", "mechanism"],
        "recommended_persona": "feynman",
        "recommended_patterns": ["first_principles_model_reconstruction", "theory_model_construction"],
        "reason": "这类问题需要先质疑隐藏假设，再建立更简洁、可证伪的模型。"
    },
    {
        "id": "anomaly_discovery",
        "label": "异常现象发现型",
        "keywords": ["anomaly", "unexpected", "surprising", "artefact", "artifact", "background", "contamination", "persistent", "unexplained"],
        "recommended_persona": "curie",
        "recommended_patterns": ["phenomenon_driven_discovery", "experimental_validation"],
        "reason": "这类问题要先证明现象真实，再通过重复测量和控制实验排除假象。"
    },
]

PERSONA_PRIORITY = {
    "goodenough": 6,
    "kariko": 7,
    "doudna": 5,
    "curie": 4,
    "feynman": 4,
    "einstein": 3,
}


def load_personas():
    with open(BASE / "personas.json", encoding="utf-8") as f:
        return {item["id"]: item for item in json.load(f)}


def score_natures(problem):
    text = problem.lower()
    scored = []
    for nature in RESEARCH_NATURES:
        hits = [keyword for keyword in nature["keywords"] if keyword in text]
        score = len(hits)
        if score:
            scored.append(
                {
                    "id": nature["id"],
                    "label": nature["label"],
                    "score": score,
                    "matched_keywords": hits,
                    "recommended_persona": nature["recommended_persona"],
                    "recommended_patterns": nature["recommended_patterns"],
                    "reason": nature["reason"],
                }
            )
    if not scored:
        scored.append(
            {
                "id": "general_research_planning",
                "label": "通用科研规划型",
                "score": 1,
                "matched_keywords": ["fallback"],
                "recommended_persona": "feynman",
                "recommended_patterns": ["research_reasoning_case", "first_principles_model_reconstruction"],
                "reason": "输入课题没有明显领域关键词，先用通用科研推理和第一性原理压缩问题范围。",
            }
        )
    return sorted(scored, key=lambda item: item["score"], reverse=True)


def choose_persona_from_natures(natures):
    nature_ids = [nature["id"] for nature in natures]
    if "material_performance_optimization" in nature_ids and "platform_failure_analysis" in nature_ids:
        material = next(n for n in natures if n["id"] == "material_performance_optimization")
        platform = next(n for n in natures if n["id"] == "platform_failure_analysis")
        if any(k in material["matched_keywords"] for k in ["catalyst", "catalysis", "co2 reduction", "selectivity", "催化剂", "选择性"]):
            return "goodenough"
        if platform["score"] > material["score"]:
            return "kariko"
    for nature in natures:
        if nature["id"] == "platform_failure_analysis" and any(
            key in nature["matched_keywords"] for key in ["failure", "fails", "repeatedly", "degradation", "unstable", "barrier", "失败", "总是", "反复"]
        ):
            return "kariko"
    best = None
    best_tuple = (-1, -1)
    for nature in natures:
        persona = nature["recommended_persona"]
        rank_tuple = (nature["score"], PERSONA_PRIORITY.get(persona, 0))
        if rank_tuple > best_tuple:
            best = persona
            best_tuple = rank_tuple
    return best or "feynman"


def merge_patterns(natures, selected_patterns):
    selected_ids = [item["pattern_id"] for item in selected_patterns]
    for nature in natures:
        for pattern_id in nature["recommended_patterns"]:
            if pattern_id not in selected_ids:
                selected_ids.append(pattern_id)
    return selected_ids[:4]


def route_research_problem(problem):
    personas = load_personas()
    natures = score_natures(problem)
    domain = detect_domain(problem)
    selected_patterns = select_patterns(problem)
    persona_id = choose_persona_from_natures(natures)
    merged_pattern_ids = merge_patterns(natures, selected_patterns)
    persona = personas[persona_id]

    return {
        "research_problem": problem,
        "detected_domain": domain,
        "detected_research_natures": natures,
        "selected_persona_id": persona_id,
        "selected_persona": {
            "id": persona["id"],
            "display_name": persona["display_name"],
            "chinese_name": persona["chinese_name"],
            "thinking_style": persona["thinking_style"],
        },
        "selected_thinking_patterns": selected_patterns,
        "merged_pattern_ids": merged_pattern_ids,
        "routing_explanation": build_explanation(domain, natures, persona, merged_pattern_ids),
    }


def build_explanation(domain, natures, persona, pattern_ids):
    primary = natures[0]
    return {
        "summary": f"该课题被判定为「{primary['label']}」，因此优先选择 {persona['chinese_name']}。",
        "domain_reason": f"底层领域分类为 `{domain}`。",
        "nature_reason": primary["reason"],
        "matched_keywords": primary["matched_keywords"],
        "why_this_persona": f"{persona['display_name']} 的思维方式是「{persona['thinking_style']}」，适合处理该类课题。",
        "why_these_patterns": f"推荐组合：{', '.join(pattern_ids)}。",
    }


def main():
    parser = argparse.ArgumentParser(description="Auto-detect research nature and route to thinking modes.")
    parser.add_argument("problem", nargs="*", help="Research topic")
    args = parser.parse_args()
    problem = " ".join(args.problem) if args.problem else "How can we improve the lifetime of perovskite solar cells?"
    print(json.dumps(route_research_problem(problem), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
