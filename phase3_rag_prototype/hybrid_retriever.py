import argparse
import json
import sys

from simple_retriever import search as bm25_search
from vector_retriever import VectorIndexError, search as vector_search


def add_source(item, source):
    sources = list(item.get("retrieval_sources", []))
    if source not in sources:
        sources.append(source)
    return {**item, "retrieval_sources": sources}


def rank_fuse(bm25_results, vector_results, top_k, rank_constant=60, bm25_weight=1.0, vector_weight=0.35):
    merged = {}

    def ensure_item(item):
        if item["id"] not in merged:
            merged[item["id"]] = {
                **item,
                "score": 0.0,
                "bm25_score": None,
                "vector_score": None,
                "bm25_rank": None,
                "vector_rank": None,
                "retrieval_sources": [],
            }
        return merged[item["id"]]

    for rank, item in enumerate(bm25_results, 1):
        target = ensure_item(item)
        target["score"] += bm25_weight / (rank_constant + rank)
        target["bm25_score"] = item.get("score")
        target["bm25_rank"] = rank
        target["matched_terms"] = item.get("matched_terms", [])
        if "bm25" not in target["retrieval_sources"]:
            target["retrieval_sources"].append("bm25")

    for rank, item in enumerate(vector_results, 1):
        target = ensure_item(item)
        target["score"] += vector_weight / (rank_constant + rank)
        target["vector_score"] = item.get("vector_score", item.get("score"))
        target["vector_rank"] = rank
        if "vector" not in target["retrieval_sources"]:
            target["retrieval_sources"].append("vector")

    ranked = sorted(
        merged.values(),
        key=lambda item: (
            item["bm25_rank"] is None,
            item["bm25_rank"] if item["bm25_rank"] is not None else item["vector_rank"],
            -item["score"],
        ),
    )[:top_k]
    for item in ranked:
        item["score"] = round(item["score"], 4)
    return ranked


def search_with_diagnostics(query, top_k=6):
    bm25_results = [add_source(item, "bm25") for item in bm25_search(query, top_k=top_k * 2)]
    diagnostics = {
        "retrieval_mode": "hybrid",
        "bm25_count": len(bm25_results),
        "vector_count": 0,
        "vector_status": "ok",
    }

    try:
        vector_results = [add_source(item, "vector") for item in vector_search(query, top_k=top_k * 2)]
    except VectorIndexError as exc:
        diagnostics["retrieval_mode"] = "bm25_fallback"
        diagnostics["vector_status"] = "unavailable"
        diagnostics["vector_error"] = str(exc)
        return bm25_results[:top_k], diagnostics

    diagnostics["vector_count"] = len(vector_results)
    return rank_fuse(bm25_results, vector_results, top_k=top_k), diagnostics


def search(query, top_k=6):
    results, _diagnostics = search_with_diagnostics(query, top_k=top_k)
    return results


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Search the ScientistMind RAG corpus with hybrid retrieval.")
    parser.add_argument("query", nargs="+", help="Research question or keywords")
    parser.add_argument("--top-k", type=int, default=6)
    args = parser.parse_args()

    results, diagnostics = search_with_diagnostics(" ".join(args.query), top_k=args.top_k)
    print(json.dumps({"diagnostics": diagnostics, "results": results}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
