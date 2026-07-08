import json
import pathlib
import statistics
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]
PHASE4 = ROOT / "phase4_scientist_agent"
PHASE5 = ROOT / "phase5_persona_agent"
BASE = pathlib.Path(__file__).resolve().parent

sys.path.insert(0, str(PHASE4))
sys.path.insert(0, str(PHASE5))

from scientist_agent import build_agent_report  # noqa: E402
from persona_agent import build_persona_report  # noqa: E402
from auto_router import route_research_problem  # noqa: E402


def load_cases():
    with open(BASE / "robustness_eval_dataset.json", encoding="utf-8") as f:
        return json.load(f)


def blob(obj):
    return json.dumps(obj, ensure_ascii=False).lower()


def evaluate_case(case):
    route = route_research_problem(case["problem"])
    scientist = build_agent_report(case["problem"])
    persona = build_persona_report(case["problem"])
    text = blob({"scientist": scientist, "persona": persona, "route": route})
    nature_ids = [n["id"] for n in route["detected_research_natures"]]
    term_hits = sum(1 for term in case["must_contain"] if term.lower() in text)
    checks = {
        "domain_hit": scientist["problem_analyzer"]["detected_domain"] == case["expected_domain"],
        "nature_hit": case["expected_nature"] in nature_ids,
        "persona_hit": route["selected_persona_id"] == case["expected_persona"],
        "term_hit_ratio": term_hits / max(len(case["must_contain"]), 1),
        "has_explanation": bool(route["routing_explanation"]["summary"]),
        "has_hypotheses": len(scientist["hypothesis_generator"]) >= 3,
        "has_experiments": len(scientist["experiment_planner"]) >= 3,
        "has_risks": "risk_analyzer" in scientist,
    }
    binary = [checks["domain_hit"], checks["nature_hit"], checks["persona_hit"], checks["has_explanation"], checks["has_hypotheses"], checks["has_experiments"], checks["has_risks"]]
    score = 0.75 * (sum(1 for item in binary if item) / len(binary)) + 0.25 * checks["term_hit_ratio"]
    return {
        "id": case["id"],
        "problem": case["problem"],
        "expected_domain": case["expected_domain"],
        "detected_domain": scientist["problem_analyzer"]["detected_domain"],
        "expected_nature": case["expected_nature"],
        "detected_natures": nature_ids,
        "expected_persona": case["expected_persona"],
        "selected_persona": route["selected_persona_id"],
        "checks": checks,
        "score": round(score, 3),
        "passed": score >= 0.82 and checks["nature_hit"] and checks["persona_hit"],
    }


def main():
    results = [evaluate_case(case) for case in load_cases()]
    summary = {
        "total": len(results),
        "passed": sum(1 for item in results if item["passed"]),
        "failed": sum(1 for item in results if not item["passed"]),
        "pass_rate": round(sum(1 for item in results if item["passed"]) / len(results), 3),
        "average_score": round(statistics.mean(item["score"] for item in results), 3),
        "results": results,
    }
    (BASE / "robustness_evaluation_results.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# Robustness Evaluation Report",
        "",
        f"- Total: {summary['total']}",
        f"- Passed: {summary['passed']}",
        f"- Failed: {summary['failed']}",
        f"- Pass rate: {summary['pass_rate']}",
        f"- Average score: {summary['average_score']}",
        "",
        "| ID | Pass | Score | Expected persona | Selected persona | Expected domain | Detected domain |",
        "|---|---|---:|---|---|---|---|",
    ]
    for item in results:
        lines.append(
            f"| {item['id']} | {item['passed']} | {item['score']} | {item['expected_persona']} | {item['selected_persona']} | {item['expected_domain']} | {item['detected_domain']} |"
        )
    (BASE / "robustness_evaluation_report.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
