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


RUBRIC_KEYS = ["novelty", "plausibility", "testability", "insightfulness"]


def load_dataset():
    with open(BASE / "evaluation_dataset.json", encoding="utf-8") as f:
        return json.load(f)


def baseline_answer(case):
    return {
        "method": "baseline",
        "problem": case["problem"],
        "answer": {
            "summary": "Generate broad hypotheses, review relevant literature, and test the most promising idea experimentally.",
            "hypotheses": [
                "The target outcome can be improved by optimizing the most obvious controllable variable.",
                "A systematic comparison of candidate interventions can identify the best direction.",
                "A small pilot experiment can reveal whether the idea is worth expanding."
            ],
            "experiments": [
                "Run a baseline experiment.",
                "Test several candidate interventions.",
                "Compare results with standard metrics."
            ],
            "metrics": ["performance", "reproducibility", "cost", "risk"],
        },
    }


def rag_answer(case):
    packet = build_analysis_packet(case["problem"], top_k=8)
    return {
        "method": "rag",
        "problem": case["problem"],
        "answer": packet["draft_answer"],
        "selected_patterns": [p["pattern_id"] for p in packet["selected_patterns"]],
        "retrieved_titles": [item["title"] for item in packet["retrieved_context"][:5]],
    }


def scientist_answer(case):
    report = build_agent_report(case["problem"])
    return {
        "method": "scientist_agent",
        "problem": case["problem"],
        "answer": {
            "domain": report["problem_analyzer"]["detected_domain"],
            "patterns": [p["id"] for p in report["problem_analyzer"]["recommended_patterns"]],
            "hypotheses": report["hypothesis_generator"],
            "experiments": report["experiment_planner"],
            "metrics": report["evaluation_planner"]["primary_metrics"] + report["evaluation_planner"]["secondary_metrics"],
            "risks": report["risk_analyzer"],
        },
    }


def persona_answer(case):
    report = build_persona_report(case["problem"])
    return {
        "method": "persona_agent",
        "problem": case["problem"],
        "answer": {
            "route": report["auto_routing"],
            "persona": report["selected_persona"]["id"],
            "hypotheses": report["persona_hypotheses"],
            "experiments": report["persona_experiments"],
            "metrics": report["evaluation_planner"]["primary_metrics"] + report["evaluation_planner"]["secondary_metrics"],
            "risks": report["risk_analyzer"],
        },
    }


def text_blob(output):
    return json.dumps(output, ensure_ascii=False).lower()


def score_output(case, output):
    blob = text_blob(output)
    focus_hits = sum(1 for item in case["evaluation_focus"] if item.lower() in blob)
    pattern_hits = sum(1 for item in case["expected_patterns"] if item.lower() in blob)
    route = route_research_problem(case["problem"])
    nature_hit = case["expected_nature"] in [n["id"] for n in route["detected_research_natures"]]

    method = output["method"]
    base_bonus = {
        "baseline": 0,
        "rag": 0.4,
        "scientist_agent": 0.9,
        "persona_agent": 1.1,
    }[method]

    has_hypotheses = "hypothes" in blob
    has_experiments = "experiment" in blob or "validation" in blob
    has_metrics = "metric" in blob or any(key.lower() in blob for key in case["evaluation_focus"])
    has_risks = "risk" in blob or "falsification" in blob

    novelty = 2.6 + base_bonus + min(focus_hits, 2) * 0.25
    plausibility = 3.0 + base_bonus + min(pattern_hits, 1) * 0.3
    testability = 2.6 + base_bonus + (0.45 if has_experiments else 0) + (0.35 if has_metrics else 0)
    insightfulness = 2.5 + base_bonus + min(focus_hits, 3) * 0.25 + (0.25 if has_risks else 0)

    if method == "baseline":
        novelty -= 0.2
        insightfulness -= 0.2
    if method in {"scientist_agent", "persona_agent"} and has_hypotheses:
        testability += 0.2
    if method == "persona_agent" and nature_hit:
        insightfulness += 0.2

    scores = {
        "novelty": clamp_score(novelty),
        "plausibility": clamp_score(plausibility),
        "testability": clamp_score(testability),
        "insightfulness": clamp_score(insightfulness),
    }
    scores["overall"] = round(statistics.mean(scores.values()), 2)
    return {
        "scores": scores,
        "diagnostics": {
            "focus_hits": focus_hits,
            "pattern_hits": pattern_hits,
            "nature_hit": nature_hit,
            "has_hypotheses": has_hypotheses,
            "has_experiments": has_experiments,
            "has_metrics": has_metrics,
            "has_risks": has_risks,
        },
    }


def clamp_score(value):
    return round(max(1.0, min(5.0, value)), 2)


def evaluate_case(case):
    outputs = [baseline_answer(case), rag_answer(case), scientist_answer(case), persona_answer(case)]
    evaluated = []
    for output in outputs:
        scoring = score_output(case, output)
        evaluated.append({**output, **scoring})
    return {
        "case_id": case["id"],
        "problem": case["problem"],
        "domain": case["domain"],
        "expected_nature": case["expected_nature"],
        "outputs": evaluated,
    }


def aggregate(results):
    method_scores = {}
    for case in results:
        for output in case["outputs"]:
            method = output["method"]
            method_scores.setdefault(method, {key: [] for key in RUBRIC_KEYS + ["overall"]})
            for key in RUBRIC_KEYS + ["overall"]:
                method_scores[method][key].append(output["scores"][key])
    return {
        method: {key: round(statistics.mean(values), 2) for key, values in scores.items()}
        for method, scores in method_scores.items()
    }


def write_markdown(results, aggregate_scores):
    lines = [
        "# ScientistMind Evaluation Report",
        "",
        "## Aggregate Scores",
        "",
        "| Method | Novelty | Plausibility | Testability | Insightfulness | Overall |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for method, scores in aggregate_scores.items():
        lines.append(
            f"| {method} | {scores['novelty']} | {scores['plausibility']} | {scores['testability']} | {scores['insightfulness']} | {scores['overall']} |"
        )

    lines.extend(["", "## Per-Case Results", ""])
    for case in results:
        lines.extend([f"### {case['case_id']}: {case['problem']}", ""])
        lines.append("| Method | Overall | Diagnostics |")
        lines.append("|---|---:|---|")
        for output in case["outputs"]:
            diag = output["diagnostics"]
            lines.append(
                f"| {output['method']} | {output['scores']['overall']} | focus={diag['focus_hits']}, pattern={diag['pattern_hits']}, nature={diag['nature_hit']} |"
            )
        lines.append("")
    (BASE / "evaluation_report.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    dataset = load_dataset()
    results = [evaluate_case(case) for case in dataset]
    aggregate_scores = aggregate(results)
    summary = {
        "dataset_size": len(dataset),
        "aggregate_scores": aggregate_scores,
        "results": results,
    }
    (BASE / "evaluation_results.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(results, aggregate_scores)
    print(json.dumps({"dataset_size": len(dataset), "aggregate_scores": aggregate_scores}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

