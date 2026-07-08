import json
import pathlib
import statistics
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]
PHASE3 = ROOT / "phase3_rag_prototype"
PHASE4 = ROOT / "phase4_scientist_agent"
PHASE5 = ROOT / "phase5_persona_agent"
BASE = pathlib.Path(__file__).resolve().parent

sys.path.insert(0, str(PHASE3))
sys.path.insert(0, str(PHASE4))
sys.path.insert(0, str(PHASE5))

from research_assistant import build_analysis_packet  # noqa: E402
from scientist_agent import build_agent_report  # noqa: E402
from persona_agent import build_persona_report  # noqa: E402
from auto_router import route_research_problem  # noqa: E402


def load_dataset():
    with open(BASE / "comprehensive_eval_dataset.json", encoding="utf-8") as f:
        return json.load(f)


def blob(obj):
    return json.dumps(obj, ensure_ascii=False).lower()


def contains_any(text, terms):
    return any(term.lower() in text for term in terms)


def eval_case(case):
    route = route_research_problem(case["problem"])
    rag = build_analysis_packet(case["problem"], top_k=8)
    scientist = build_agent_report(case["problem"])
    persona = build_persona_report(case["problem"])

    route_natures = [n["id"] for n in route["detected_research_natures"]]
    route_patterns = route["merged_pattern_ids"]
    rag_titles = [r["title"] for r in rag["retrieved_context"][:5]]
    scientist_text = blob(scientist)
    persona_text = blob(persona)
    expected_terms = case["expected_terms"]

    checks = {
        "domain_hit": scientist["problem_analyzer"]["detected_domain"] == case["expected_domain"],
        "nature_hit": case["expected_nature"] in route_natures,
        "persona_hit": route["selected_persona_id"] == case["expected_persona"],
        "pattern_hit": any(p in route_patterns for p in case["expected_patterns"]),
        "rag_has_relevant_context": contains_any("\n".join(rag_titles).lower(), expected_terms + case["expected_patterns"]),
        "scientist_has_expected_terms": sum(1 for term in expected_terms if term.lower() in scientist_text),
        "persona_has_expected_terms": sum(1 for term in expected_terms if term.lower() in persona_text),
        "has_falsification": "falsification" in scientist_text or "falsify" in scientist_text,
        "has_risk": "risk" in scientist_text,
        "has_metrics": "metrics" in scientist_text or "primary_metrics" in scientist_text,
        "has_resources": "required_resources" in scientist_text,
        "has_quality_scores": "quality_score" in scientist_text,
    }

    score = score_checks(checks, len(expected_terms))
    return {
        "id": case["id"],
        "problem": case["problem"],
        "expected_domain": case["expected_domain"],
        "detected_domain": scientist["problem_analyzer"]["detected_domain"],
        "expected_nature": case["expected_nature"],
        "detected_natures": route_natures,
        "expected_persona": case["expected_persona"],
        "selected_persona": route["selected_persona_id"],
        "expected_patterns": case["expected_patterns"],
        "selected_patterns": route_patterns,
        "top_rag_titles": rag_titles,
        "checks": checks,
        "score": score,
        "passed": score["overall"] >= 0.78 and checks["nature_hit"] and checks["persona_hit"],
    }


def score_checks(checks, expected_term_count):
    binary_keys = [
        "domain_hit",
        "nature_hit",
        "persona_hit",
        "pattern_hit",
        "rag_has_relevant_context",
        "has_falsification",
        "has_risk",
        "has_metrics",
        "has_resources",
        "has_quality_scores",
    ]
    binary_score = sum(1 for key in binary_keys if checks[key]) / len(binary_keys)
    scientist_term_score = min(checks["scientist_has_expected_terms"] / max(expected_term_count, 1), 1.0)
    persona_term_score = min(checks["persona_has_expected_terms"] / max(expected_term_count, 1), 1.0)
    overall = 0.65 * binary_score + 0.20 * scientist_term_score + 0.15 * persona_term_score
    return {
        "binary_score": round(binary_score, 3),
        "scientist_term_score": round(scientist_term_score, 3),
        "persona_term_score": round(persona_term_score, 3),
        "overall": round(overall, 3),
    }


def aggregate(results):
    total = len(results)
    pass_count = sum(1 for r in results if r["passed"])
    avg = round(statistics.mean(r["score"]["overall"] for r in results), 3)
    by_domain = {}
    for item in results:
        domain = item["expected_domain"]
        by_domain.setdefault(domain, []).append(item["score"]["overall"])
    return {
        "total": total,
        "passed": pass_count,
        "failed": total - pass_count,
        "pass_rate": round(pass_count / total, 3),
        "average_score": avg,
        "by_expected_domain": {domain: round(statistics.mean(scores), 3) for domain, scores in by_domain.items()},
    }


def write_report(results, summary):
    lines = [
        "# Comprehensive Evaluation Report",
        "",
        "## Summary",
        "",
        f"- Total: {summary['total']}",
        f"- Passed: {summary['passed']}",
        f"- Failed: {summary['failed']}",
        f"- Pass rate: {summary['pass_rate']}",
        f"- Average score: {summary['average_score']}",
        "",
        "## Domain Scores",
        "",
        "| Expected domain | Score |",
        "|---|---:|",
    ]
    for domain, score in summary["by_expected_domain"].items():
        lines.append(f"| {domain} | {score} |")

    lines.extend(["", "## Case Details", "", "| ID | Pass | Score | Domain | Nature | Persona | Missing / weak checks |", "|---|---|---:|---|---|---|---|"])
    for item in results:
        weak = [key for key, value in item["checks"].items() if value is False or value == 0]
        lines.append(
            f"| {item['id']} | {item['passed']} | {item['score']['overall']} | "
            f"{item['detected_domain']} | {', '.join(item['detected_natures'][:2])} | "
            f"{item['selected_persona']} | {', '.join(weak[:6])} |"
        )
    (BASE / "comprehensive_evaluation_report.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    dataset = load_dataset()
    results = [eval_case(case) for case in dataset]
    summary = aggregate(results)
    output = {"summary": summary, "results": results}
    (BASE / "comprehensive_evaluation_results.json").write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    write_report(results, summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
