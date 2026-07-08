import json
import pathlib

from scientist_agent import build_agent_report


BASE = pathlib.Path(__file__).resolve().parent


TEST_PROBLEMS = [
    {
        "problem": "How can we improve the lifetime of perovskite solar cells?",
        "expected_domain": "solar_materials",
        "expected_patterns": ["material_structure_property_mechanism", "long_term_anomaly_tracking"],
    },
    {
        "problem": "How can we improve battery energy density with a new cathode material?",
        "expected_domain": "battery_materials",
        "expected_patterns": ["material_structure_property_mechanism"],
    },
    {
        "problem": "Why does this mRNA delivery platform repeatedly cause inflammation and low protein expression?",
        "expected_domain": "bioengineering",
        "expected_patterns": ["long_term_anomaly_tracking"],
    },
    {
        "problem": "What detector or measurement method can observe weak gravitational signals?",
        "expected_domain": "measurement_physics",
        "expected_patterns": ["instrument_method_invention", "experimental_validation"],
    },
    {
        "problem": "Can a bacterial immune mechanism be turned into a programmable gene editing tool?",
        "expected_domain": "bioengineering",
        "expected_patterns": ["natural_mechanism_transfer_tool_building"],
    },
    {
        "problem": "Can we build a simpler theory model for disorder and fluctuations in complex systems?",
        "expected_domain": "theory_physics",
        "expected_patterns": ["first_principles_model_reconstruction", "theory_model_construction"],
    },
]


def evaluate(problem_case):
    report = build_agent_report(problem_case["problem"])
    analyzer = report["problem_analyzer"]
    selected = [item["id"] for item in analyzer["recommended_patterns"]]
    pattern_hit = any(pattern in selected for pattern in problem_case["expected_patterns"])
    domain_hit = analyzer["detected_domain"] == problem_case["expected_domain"]
    has_three_hypotheses = len(report["hypothesis_generator"]) >= 3
    has_experiments = len(report["experiment_planner"]) >= 3
    has_quality_scores = all("quality_score" in item for item in report["hypothesis_generator"])
    has_risk_analysis = "risk_analyzer" in report and bool(report["risk_analyzer"].get("domain_risks"))
    has_timeline = "project_timeline" in report and len(report["project_timeline"]) >= 5
    has_resources = all("required_resources" in item for item in report["experiment_planner"])
    passed = (
        domain_hit
        and pattern_hit
        and has_three_hypotheses
        and has_experiments
        and has_quality_scores
        and has_risk_analysis
        and has_timeline
        and has_resources
    )
    return {
        "problem": problem_case["problem"],
        "passed": passed,
        "expected_domain": problem_case["expected_domain"],
        "detected_domain": analyzer["detected_domain"],
        "expected_patterns": problem_case["expected_patterns"],
        "selected_patterns": selected,
        "has_three_hypotheses": has_three_hypotheses,
        "has_experiments": has_experiments,
        "has_quality_scores": has_quality_scores,
        "has_risk_analysis": has_risk_analysis,
        "has_timeline": has_timeline,
        "has_resources": has_resources,
    }


def main():
    results = [evaluate(case) for case in TEST_PROBLEMS]
    summary = {
        "total": len(results),
        "passed": sum(1 for item in results if item["passed"]),
        "failed": sum(1 for item in results if not item["passed"]),
        "results": results,
    }
    (BASE / "agent_eval_results.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
