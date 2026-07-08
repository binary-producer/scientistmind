import json
import pathlib

from research_assistant import build_analysis_packet


BASE = pathlib.Path(__file__).resolve().parent


EVAL_CASES = [
    {
        "query": "How can we improve battery energy density with a new cathode material?",
        "expected_patterns": ["material_structure_property_mechanism"],
        "expected_titles": ["Goodenough", "Material Structure"],
    },
    {
        "query": "How can we improve the lifetime of perovskite solar cells?",
        "expected_patterns": ["material_structure_property_mechanism", "long_term_anomaly_tracking"],
        "expected_titles": ["Material Structure", "Long-Term Anomaly"],
    },
    {
        "query": "Why does this mRNA delivery platform repeatedly cause inflammation and low protein expression?",
        "expected_patterns": ["long_term_anomaly_tracking"],
        "expected_titles": ["Kariko", "Long-Term Anomaly"],
    },
    {
        "query": "Can a bacterial immune mechanism be turned into a programmable gene editing tool?",
        "expected_patterns": ["natural_mechanism_transfer_tool_building"],
        "expected_titles": ["Doudna", "Natural Mechanism"],
    },
    {
        "query": "What detector or measurement method can observe weak gravitational signals?",
        "expected_patterns": ["instrument_method_invention", "experimental_validation"],
        "expected_titles": ["Instrument-Method", "Experimental Validation"],
    },
    {
        "query": "How can we test whether a surprising quantum signal is real or an artefact?",
        "expected_patterns": ["phenomenon_driven_discovery", "experimental_validation"],
        "expected_titles": ["Phenomenon-Driven", "Experimental Validation"],
    },
    {
        "query": "Can we build a simpler theory model for disorder and fluctuations in complex systems?",
        "expected_patterns": ["first_principles_model_reconstruction", "theory_model_construction"],
        "expected_titles": ["Theory-Model", "First-Principles"],
    },
]


def contains_any(text, needles):
    lowered = text.lower()
    return any(needle.lower() in lowered for needle in needles)


def evaluate_case(case):
    packet = build_analysis_packet(case["query"], top_k=8)
    selected_ids = [item["pattern_id"] for item in packet["selected_patterns"]]
    retrieved_titles = [item["title"] for item in packet["retrieved_context"]]
    title_blob = "\n".join(retrieved_titles[:5])

    pattern_hits = [pid for pid in case["expected_patterns"] if pid in selected_ids]
    title_hit = contains_any(title_blob, case["expected_titles"])
    passed = bool(pattern_hits) and title_hit

    return {
        "query": case["query"],
        "passed": passed,
        "expected_patterns": case["expected_patterns"],
        "selected_patterns": selected_ids,
        "pattern_hits": pattern_hits,
        "expected_title_keywords": case["expected_titles"],
        "top_titles": retrieved_titles[:5],
    }


def main():
    results = [evaluate_case(case) for case in EVAL_CASES]
    summary = {
        "total": len(results),
        "passed": sum(1 for item in results if item["passed"]),
        "failed": sum(1 for item in results if not item["passed"]),
        "results": results,
    }
    (BASE / "rag_eval_results.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = [
        "# RAG 检索与模式选择评测",
        "",
        f"- Total: {summary['total']}",
        f"- Passed: {summary['passed']}",
        f"- Failed: {summary['failed']}",
        "",
        "| Query | Pass | Selected patterns | Top retrieved titles |",
        "|---|---|---|---|",
    ]
    for item in results:
        lines.append(
            f"| {item['query']} | {item['passed']} | {', '.join(item['selected_patterns'])} | {'; '.join(item['top_titles'])} |"
        )
    (BASE / "rag_eval_report.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
