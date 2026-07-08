import json
import pathlib

from auto_router import route_research_problem


BASE = pathlib.Path(__file__).resolve().parent


TESTS = [
    {
        "problem": "How can we improve battery energy density with a new cathode material?",
        "expected_nature": "material_performance_optimization",
        "expected_persona": "goodenough",
    },
    {
        "problem": "How can we improve the lifetime of perovskite solar cells?",
        "expected_nature": "material_performance_optimization",
        "expected_persona": "goodenough",
    },
    {
        "problem": "Why does this mRNA delivery platform repeatedly cause inflammation?",
        "expected_nature": "platform_failure_analysis",
        "expected_persona": "kariko",
    },
    {
        "problem": "Can a bacterial immune mechanism become a programmable gene editing tool?",
        "expected_nature": "bio_tool_engineering",
        "expected_persona": "doudna",
    },
    {
        "problem": "What detector or measurement method can observe weak gravitational signals?",
        "expected_nature": "measurement_method_invention",
        "expected_persona": "curie",
    },
    {
        "problem": "Can we build a simpler theory model for disorder and fluctuations?",
        "expected_nature": "theory_model_reconstruction",
        "expected_persona": "feynman",
    },
    {
        "problem": "How should we study a persistent unexplained experimental anomaly?",
        "expected_nature": "anomaly_discovery",
        "expected_persona": "curie",
    },
]


def evaluate(test):
    route = route_research_problem(test["problem"])
    nature_ids = [item["id"] for item in route["detected_research_natures"]]
    persona_hit = route["selected_persona_id"] == test["expected_persona"]
    nature_hit = test["expected_nature"] in nature_ids
    has_explanation = bool(route["routing_explanation"]["summary"])
    passed = persona_hit and nature_hit and has_explanation
    return {
        "problem": test["problem"],
        "passed": passed,
        "expected_nature": test["expected_nature"],
        "detected_natures": nature_ids,
        "expected_persona": test["expected_persona"],
        "selected_persona": route["selected_persona_id"],
        "has_explanation": has_explanation,
    }


def main():
    results = [evaluate(test) for test in TESTS]
    summary = {
        "total": len(results),
        "passed": sum(1 for item in results if item["passed"]),
        "failed": sum(1 for item in results if not item["passed"]),
        "results": results,
    }
    (BASE / "auto_router_eval_results.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
