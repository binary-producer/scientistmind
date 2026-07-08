import json
import pathlib
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]
PHASE2 = ROOT / "phase2_thinking_patterns"
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(PHASE2))

from hybrid_retriever import search_with_diagnostics as hybrid_search  # noqa: E402
from simple_retriever import search as bm25_search  # noqa: E402
from select_pattern import select_patterns  # noqa: E402


def compact_context(results, max_chars=900):
    context = []
    for item in results:
        text = item["text"]
        if len(text) > max_chars:
            text = text[:max_chars].rstrip() + "..."
        context.append(
            {
                "title": item["title"],
                "doc_type": item["doc_type"],
                "score": item["score"],
                "bm25_score": item.get("bm25_score"),
                "vector_score": item.get("vector_score"),
                "retrieval_sources": item.get("retrieval_sources", []),
                "matched_terms": item.get("matched_terms", []),
                "excerpt": text,
                "sources": item.get("metadata", {}).get("sources", []),
            }
        )
    return context


def build_retrieval_query(problem, selected_patterns):
    pattern_terms = []
    for pattern in selected_patterns:
        pattern_terms.extend([pattern["display_name"], pattern["chinese_name"], pattern["pattern_id"]])
        pattern_terms.extend(pattern["steps"])
    return problem + " " + " ".join(pattern_terms)


def retrieve(query, top_k, retrieval_mode):
    if retrieval_mode == "bm25":
        results = bm25_search(query, top_k=top_k)
        return results, {
            "retrieval_mode": "bm25",
            "bm25_count": len(results),
            "vector_count": 0,
            "vector_status": "disabled",
        }
    if retrieval_mode == "hybrid":
        return hybrid_search(query, top_k=top_k)
    raise ValueError(f"Unknown retrieval_mode: {retrieval_mode}")


def merge_diverse_results(primary_results, expanded_results, top_k):
    merged = []
    seen = set()
    doc_type_limits = {
        "thinking_pattern": 3,
        "deep_scientist_case": 3,
        "physics_nobel_index": 3,
    }
    doc_type_counts = {}

    def add_item(item):
        if item["id"] in seen:
            return False
        doc_type = item["doc_type"]
        if doc_type_counts.get(doc_type, 0) >= doc_type_limits.get(doc_type, top_k):
            return False
        seen.add(item["id"])
        doc_type_counts[doc_type] = doc_type_counts.get(doc_type, 0) + 1
        merged.append(item)
        return True

    # The original research question is the best source for domain-specific cases.
    for item in primary_results:
        add_item(item)
        if len(merged) >= top_k:
            return merged

    # The expanded query brings in the selected pattern templates.
    for item in expanded_results:
        add_item(item)
        if len(merged) >= top_k:
            return merged

    # If quotas were too strict, fill remaining slots by score.
    for item in sorted(primary_results + expanded_results, key=lambda x: x["score"], reverse=True):
        if item["id"] not in seen:
            merged.append(item)
            seen.add(item["id"])
        if len(merged) >= top_k:
            break
    return merged


def build_analysis_packet(problem, top_k=8, retrieval_mode="hybrid"):
    selected_patterns = select_patterns(problem)
    retrieval_query = build_retrieval_query(problem, selected_patterns)
    primary_results, primary_diagnostics = retrieve(problem, top_k=top_k * 2, retrieval_mode=retrieval_mode)
    expanded_results, expanded_diagnostics = retrieve(retrieval_query, top_k=top_k * 2, retrieval_mode=retrieval_mode)
    results = merge_diverse_results(primary_results, expanded_results, top_k=top_k)
    context = compact_context(results)
    return {
        "research_problem": problem,
        "retrieval_mode": retrieval_mode,
        "retrieval_diagnostics": {
            "primary": primary_diagnostics,
            "expanded": expanded_diagnostics,
        },
        "selected_patterns": selected_patterns,
        "retrieved_context": context,
        "llm_prompt": build_llm_prompt(problem, selected_patterns, context),
        "draft_answer": heuristic_answer(problem, selected_patterns, context),
    }


def build_llm_prompt(problem, selected_patterns, context):
    pattern_block = "\n\n".join(
        [
            f"Pattern: {p['display_name']} ({p['chinese_name']})\n"
            f"Core question: {p['core_question']}\n"
            "Steps:\n" + "\n".join(f"- {step}" for step in p["steps"])
            for p in selected_patterns
        ]
    )
    context_block = "\n\n".join(
        [
            f"[{i+1}] {item['title']} ({item['doc_type']}, score={item['score']})\n"
            f"Retrieval sources: {', '.join(item.get('retrieval_sources', []))}\n"
            f"Matched terms: {', '.join(item.get('matched_terms', []))}\n"
            f"{item['excerpt']}"
            for i, item in enumerate(context)
        ]
    )
    return (
        "You are ScientistMind-Agent v1. Use the selected scientist thinking patterns and retrieved context.\n\n"
        f"Research problem:\n{problem}\n\n"
        f"Selected thinking patterns:\n{pattern_block}\n\n"
        f"Retrieved context:\n{context_block}\n\n"
        "Return a structured research ideation answer with:\n"
        "1. Problem decomposition\n"
        "2. Key bottlenecks or hidden assumptions\n"
        "3. 3 hypotheses\n"
        "4. Experiments or validation plan\n"
        "5. Evaluation metrics\n"
        "6. Risks and failure modes\n"
        "7. Which scientist thinking pattern influenced each hypothesis\n"
        "8. Which retrieved sources support each hypothesis\n"
    )


def heuristic_answer(problem, selected_patterns, context):
    pattern_names = ", ".join(p["chinese_name"] for p in selected_patterns) or "通用科研推理"
    top_sources = [item["title"] for item in context[:3]]
    first_pattern = selected_patterns[0] if selected_patterns else None
    last_pattern = selected_patterns[-1] if selected_patterns else None
    steps = first_pattern["steps"] if first_pattern else []

    return {
        "summary": f"该问题建议优先使用：{pattern_names}。",
        "problem_decomposition": [
            "Clarify the target outcome and measurable success metric.",
            "Identify the bottleneck, hidden assumption, or repeated failure pattern.",
            "Map the problem to a small number of testable hypotheses.",
        ],
        "pattern_guided_steps": steps,
        "hypothesis_seeds": [
            {
                "hypothesis": "A key bottleneck can be reframed as a mechanism rather than a surface symptom.",
                "inspired_by": first_pattern["pattern_id"] if first_pattern else "research_reasoning_case",
                "supporting_context": top_sources[:2],
            },
            {
                "hypothesis": "A better measurement or comparison may reveal which mechanism dominates.",
                "inspired_by": "experimental_validation",
                "supporting_context": top_sources[:3],
            },
            {
                "hypothesis": "A minimal intervention should be tested before expanding to broad optimization.",
                "inspired_by": last_pattern["pattern_id"] if last_pattern else "research_reasoning_case",
                "supporting_context": top_sources[:2],
            },
        ],
        "suggested_validation": [
            "Define baseline and control conditions.",
            "Choose one decisive measurement for each hypothesis.",
            "Compare results against at least one competing explanation.",
        ],
        "retrieval_diagnostics": [
            {
                "title": item["title"],
                "doc_type": item["doc_type"],
                "score": item["score"],
                "bm25_score": item.get("bm25_score"),
                "vector_score": item.get("vector_score"),
                "retrieval_sources": item.get("retrieval_sources", []),
                "matched_terms": item.get("matched_terms", []),
            }
            for item in context[:5]
        ],
        "retrieved_reference_titles": top_sources,
    }


def main():
    import argparse

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Build a ScientistMind RAG analysis packet.")
    parser.add_argument("problem", nargs="*", help="Research problem")
    parser.add_argument("--retrieval-mode", choices=["hybrid", "bm25"], default="hybrid")
    args = parser.parse_args()
    problem = " ".join(args.problem) if args.problem else "How can we improve the lifetime of perovskite solar cells?"
    packet = build_analysis_packet(problem, retrieval_mode=args.retrieval_mode)
    print(json.dumps(packet, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
