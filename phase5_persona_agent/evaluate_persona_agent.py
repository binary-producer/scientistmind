import json
import pathlib

from persona_agent import build_persona_report


BASE = pathlib.Path(__file__).resolve().parent


TESTS = [
    {
        "problem": "How can we improve the lifetime of perovskite solar cells?",
        "mode": "goodenough",
        "expected_extra_control_contains": "structure-property",
    },
    {
        "problem": "Why does this mRNA delivery platform repeatedly cause inflammation?",
        "mode": "kariko",
        "expected_extra_control_contains": "before-after",
    },
    {
        "problem": "Can a bacterial immune mechanism become a programmable gene editing tool?",
        "mode": "doudna",
        "expected_extra_control_contains": "off-target",
    },
    {
        "problem": "Can we build a simpler theory model for disorder and fluctuations?",
        "mode": "feynman",
        "expected_extra_control_contains": "falsify",
    },
    {
        "problem": "How should we study a persistent unexplained experimental anomaly?",
        "mode": "curie",
        "expected_extra_control_contains": "background",
    },
]


def evaluate(test):
    report = build_persona_report(test["problem"], mode=test["mode"])
    controls = " ".join(item["extra_control"] for item in report["persona_experiments"]).lower()
    has_mode = report["selected_persona"]["id"] == test["mode"]
    has_expected_control = test["expected_extra_control_contains"].lower() in controls
    has_prompt = bool(report["persona_llm_prompt"])
    has_hypotheses = len(report["persona_hypotheses"]) >= 3
    passed = has_mode and has_expected_control and has_prompt and has_hypotheses
    return {
        "problem": test["problem"],
        "mode": test["mode"],
        "passed": passed,
        "has_mode": has_mode,
        "has_expected_control": has_expected_control,
        "has_prompt": has_prompt,
        "has_hypotheses": has_hypotheses,
    }


def main():
    results = [evaluate(test) for test in TESTS]
    summary = {
        "total": len(results),
        "passed": sum(1 for item in results if item["passed"]),
        "failed": sum(1 for item in results if not item["passed"]),
        "results": results,
    }
    (BASE / "persona_eval_results.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

