import json
import pathlib
import sys


BASE = pathlib.Path(__file__).resolve().parent

PHRASE_BONUSES = [
    {
        "phrases": ["gene editing", "crispr", "cas9", "programmable", "bacterial immune"],
        "pattern_id": "natural_mechanism_transfer_tool_building",
        "bonus": 4,
    },
    {
        "phrases": ["mrna", "inflammation", "delivery platform", "low protein expression"],
        "pattern_id": "long_term_anomaly_tracking",
        "bonus": 3,
    },
    {
        "phrases": ["perovskite", "solar cell", "solar cells", "photovoltaic"],
        "pattern_id": "material_structure_property_mechanism",
        "bonus": 4,
    },
    {
        "phrases": ["lifetime", "stability", "degradation", "degrade"],
        "pattern_id": "long_term_anomaly_tracking",
        "bonus": 2,
    },
    {
        "phrases": ["detector", "measurement method", "precision", "resolution"],
        "pattern_id": "instrument_method_invention",
        "bonus": 3,
    },
    {
        "phrases": ["test whether", "distinguish", "artefact", "artifact"],
        "pattern_id": "experimental_validation",
        "bonus": 2,
    },
]


def load_json(name):
    with open(BASE / name, encoding="utf-8") as f:
        return json.load(f)


def select_patterns(problem):
    text = problem.lower()
    patterns = {p["id"]: p for p in load_json("thinking_patterns.json")}
    rules = load_json("pattern_selector_rules.json")

    scored = {}
    reasons = {}
    for rule in rules["selection_rules"]:
        hits = [kw for kw in rule["if_problem_contains"] if kw.lower() in text]
        if not hits:
            continue
        for pattern_id in rule["prefer_patterns"]:
            scored[pattern_id] = scored.get(pattern_id, 0) + len(hits)
            reasons.setdefault(pattern_id, []).extend(hits)

    for bonus_rule in PHRASE_BONUSES:
        hits = [phrase for phrase in bonus_rule["phrases"] if phrase in text]
        if not hits:
            continue
        pattern_id = bonus_rule["pattern_id"]
        scored[pattern_id] = scored.get(pattern_id, 0) + bonus_rule["bonus"] * len(hits)
        reasons.setdefault(pattern_id, []).extend(hits)

    if not scored:
        scored = {pid: 1 for pid in rules["fallback_patterns"] if pid in patterns}
        for pid in scored:
            reasons[pid] = ["fallback"]

    ranked = sorted(scored.items(), key=lambda item: item[1], reverse=True)[:3]
    return [
        {
            "pattern_id": pattern_id,
            "score": score,
            "matched_keywords": sorted(set(reasons[pattern_id])),
            "display_name": patterns[pattern_id]["display_name"],
            "chinese_name": patterns[pattern_id]["chinese_name"],
            "core_question": patterns[pattern_id]["core_question"],
            "steps": patterns[pattern_id]["pattern_steps"],
        }
        for pattern_id, score in ranked
        if pattern_id in patterns
    ]


def main():
    if len(sys.argv) > 1:
        problem = " ".join(sys.argv[1:])
    else:
        problem = "How can we improve the lifetime of perovskite solar cells?"

    result = {
        "research_problem": problem,
        "recommended_patterns": select_patterns(problem),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
