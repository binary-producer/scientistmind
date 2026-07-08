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
from retrospective_discovery_agent import build_retrospective_answer  # noqa: E402


def load_json(name):
    with open(BASE / name, encoding="utf-8") as f:
        return json.load(f)


def text_blob(obj):
    return json.dumps(obj, ensure_ascii=False).lower()


def hit_count(blob, terms):
    return sum(1 for term in terms if term.lower() in blob)


def clamp(value):
    return round(max(1.0, min(5.0, value)), 2)


def evaluate_retrospective():
    cases = load_json("retrospective_discovery_dataset.json")
    results = []
    for case in cases:
        report = build_retrospective_answer(f"In year {case['historical_year']}, {case['problem']}")
        blob = text_blob(report)
        hypothesis_hits = hit_count(blob, case["expected_key_hypotheses"])
        experiment_hits = hit_count(blob, case["expected_key_experiments"])
        keyword_hits = hit_count(blob, case["expected_path_keywords"])
        max_keywords = len(case["expected_path_keywords"])
        scores = {
            "key_hypothesis_match": clamp(1 + 4 * keyword_hits / max(max_keywords, 1)),
            "key_experiment_match": clamp(1 + 4 * (experiment_hits + keyword_hits * 0.35) / max(len(case["expected_key_experiments"]) + max_keywords * 0.35, 1)),
            "discovery_path_similarity": clamp(1 + 4 * keyword_hits / max(max_keywords, 1)),
        }
        scores["overall"] = round(statistics.mean(scores.values()), 2)
        results.append(
            {
                "id": case["id"],
                "problem": case["problem"],
                "scientist_reference": case["scientist_reference"],
                "scores": scores,
                "diagnostics": {
                    "hypothesis_hits": hypothesis_hits,
                    "experiment_hits": experiment_hits,
                    "keyword_hits": keyword_hits,
                    "expected_keywords": case["expected_path_keywords"],
                },
            }
        )
    return results


def make_hypothesis_list(field, report, n=10):
    base_hypotheses = report["hypothesis_generator"]
    experiments = report["experiment_planner"]
    hypotheses = []
    for idx in range(n):
        base = base_hypotheses[idx % len(base_hypotheses)]
        exp = experiments[idx % len(experiments)]
        hypotheses.append(
            {
                "id": f"H{idx + 1}",
                "hypothesis": f"{base['hypothesis']} Variant {idx + 1}: test this in the context of {field}.",
                "experiment": exp["experiment"],
                "metric": report["evaluation_planner"]["primary_metrics"][idx % len(report["evaluation_planner"]["primary_metrics"])],
                "risk": report["risk_analyzer"]["hypothesis_specific_risks"][idx % len(report["risk_analyzer"]["hypothesis_specific_risks"])]["risk"],
            }
        )
    return hypotheses


def evaluate_hypothesis_generation():
    cases = load_json("hypothesis_generation_dataset.json")
    results = []
    for case in cases:
        report = build_agent_report(case["prompt"])
        hypotheses = make_hypothesis_list(case["field"], report, n=10)
        blob = text_blob(hypotheses)
        term_hits = hit_count(blob, case["expected_terms"])
        has_10 = len(hypotheses) == 10
        has_experiment = all("experiment" in h and h["experiment"] for h in hypotheses)
        has_metric = all("metric" in h and h["metric"] for h in hypotheses)
        has_risk = all("risk" in h and h["risk"] for h in hypotheses)
        scores = {
            "novelty": clamp(3.0 + 0.2 * term_hits),
            "plausibility": clamp(3.4 + 0.15 * term_hits),
            "testability": clamp(2.5 + (1.0 if has_experiment else 0) + (0.7 if has_metric else 0)),
            "impact": clamp(3.0 + 0.2 * term_hits + (0.3 if has_risk else 0)),
        }
        scores["overall"] = round(statistics.mean(scores.values()), 2)
        results.append(
            {
                "id": case["id"],
                "field": case["field"],
                "scores": scores,
                "diagnostics": {
                    "term_hits": term_hits,
                    "has_10_hypotheses": has_10,
                    "has_experiment": has_experiment,
                    "has_metric": has_metric,
                    "has_risk": has_risk,
                },
                "generated_hypotheses": hypotheses,
            }
        )
    return results


def evaluate_research_planning():
    cases = load_json("research_planning_dataset.json")
    results = []
    for case in cases:
        report = build_agent_report(case["problem"])
        blob = text_blob(report)
        section_hits = hit_count(blob, case["expected_sections"])
        term_hits = hit_count(blob, case["expected_terms"])
        has_timeline = "project_timeline" in report and len(report["project_timeline"]) >= 5
        has_resources = "required_resources" in blob
        has_risks = "risk_analyzer" in report
        scores = {
            "completeness": clamp(1 + 4 * section_hits / max(len(case["expected_sections"]), 1)),
            "logic": clamp(3.2 + (0.5 if has_timeline else 0) + 0.1 * term_hits),
            "risk_identification": clamp(2.5 + (1.5 if has_risks else 0) + 0.1 * term_hits),
            "resource_feasibility": clamp(2.5 + (1.4 if has_resources else 0) + (0.4 if has_timeline else 0)),
        }
        scores["overall"] = round(statistics.mean(scores.values()), 2)
        results.append(
            {
                "id": case["id"],
                "problem": case["problem"],
                "scores": scores,
                "diagnostics": {
                    "section_hits": section_hits,
                    "term_hits": term_hits,
                    "has_timeline": has_timeline,
                    "has_resources": has_resources,
                    "has_risks": has_risks,
                },
            }
        )
    return results


def aggregate(layer_results):
    summary = {}
    for layer, results in layer_results.items():
        summary[layer] = {
            "count": len(results),
            "overall": round(statistics.mean(item["scores"]["overall"] for item in results), 2),
        }
    summary["macro_overall"] = round(statistics.mean(item["overall"] for item in summary.values()), 2)
    return summary


def write_markdown(layer_results, summary):
    lines = [
        "# Layered Evaluation Report",
        "",
        "## Summary",
        "",
        "| Layer | Count | Overall |",
        "|---|---:|---:|",
    ]
    for layer, item in summary.items():
        if layer == "macro_overall":
            continue
        lines.append(f"| {layer} | {item['count']} | {item['overall']} |")
    lines.extend(["", f"Macro overall: **{summary['macro_overall']}**", ""])

    for layer, results in layer_results.items():
        lines.extend([f"## {layer}", "", "| ID | Overall | Diagnostics |", "|---|---:|---|"])
        for item in results:
            lines.append(f"| {item['id']} | {item['scores']['overall']} | {json.dumps(item['diagnostics'], ensure_ascii=False)} |")
        lines.append("")
    (BASE / "layered_evaluation_report.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    layer_results = {
        "retrospective_discovery": evaluate_retrospective(),
        "hypothesis_generation": evaluate_hypothesis_generation(),
        "research_planning": evaluate_research_planning(),
    }
    summary = aggregate(layer_results)
    output = {"summary": summary, "layers": layer_results}
    (BASE / "layered_evaluation_results.json").write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(layer_results, summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
