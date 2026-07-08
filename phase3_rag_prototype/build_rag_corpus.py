import json
import pathlib


ROOT = pathlib.Path(__file__).resolve().parents[1]
PHASE1 = ROOT / "phase1_scientist_thinking"
PHASE2 = ROOT / "phase2_thinking_patterns"
OUT = ROOT / "phase3_rag_prototype"


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def make_doc(doc_id, title, doc_type, text, metadata):
    return {
        "id": doc_id,
        "title": title,
        "doc_type": doc_type,
        "text": text.strip(),
        "metadata": metadata,
    }


def build_deep_case_docs():
    cases = load_json(PHASE1 / "scientist_cases.json")
    docs = []
    for case in cases:
        parts = [
            f"Scientist: {case['scientist']}",
            f"Field: {case['field']}",
            f"Discovery: {case['main_discovery']}",
            f"Thinking pattern: {case['thinking_pattern_name']}",
            f"What was discovered: {case['what_was_discovered']}",
            f"How it was discovered: {case['how_it_was_discovered']}",
            "Turning points: " + "; ".join(case["turning_points"]),
            f"Hypothesis: {case['hypothesis']}",
            "Validation: " + "; ".join(case["validation"]),
            "Agent template: " + " -> ".join(case["agent_template"]),
            "Suitable tasks: " + "; ".join(case["suitable_tasks"]),
        ]
        docs.append(
            make_doc(
                doc_id=f"deep_case::{case['id']}",
                title=f"{case['scientist']} - {case['thinking_pattern_name']}",
                doc_type="deep_scientist_case",
                text="\n".join(parts),
                metadata={
                    "scientist": case["scientist"],
                    "field": case["field"],
                    "pattern": case["thinking_pattern_name"],
                    "sources": case["sources"],
                },
            )
        )
    return docs


def build_physics_index_docs():
    rows = load_json(PHASE1 / "physics_nobel_60_reading_index.json")
    docs = []
    for row in rows:
        resources = row["official_resources"]
        parts = [
            f"Scientist: {row['name']}",
            f"Field: Physics",
            f"Nobel year: {row['year']}",
            f"Official motivation: {row['official_motivation']}",
            f"Broad thinking pattern: {row['broad_thinking_pattern']}",
            "Agent template seed: " + " -> ".join(row["agent_template_seed"]),
            "Extraction questions: " + "; ".join(row["phase1_extraction_questions"]),
            f"Facts: {resources['facts']}",
            f"Lecture/article: {resources['lecture_or_article']}",
            f"Biographical/memoir: {resources['biographical_or_memoir']}",
            f"Interview: {resources['interview']}",
        ]
        docs.append(
            make_doc(
                doc_id=f"physics_index::{row['id']}",
                title=f"{row['name']} - Physics Nobel {row['year']}",
                doc_type="physics_nobel_index",
                text="\n".join(parts),
                metadata={
                    "scientist": row["name"],
                    "year": row["year"],
                    "pattern": row["broad_thinking_pattern"],
                    "sources": list(resources.values()),
                },
            )
        )
    return docs


def build_pattern_docs():
    patterns = load_json(PHASE2 / "thinking_patterns.json")
    docs = []
    for pattern in patterns:
        parts = [
            f"Pattern ID: {pattern['id']}",
            f"Pattern name: {pattern['display_name']}",
            f"Chinese name: {pattern['chinese_name']}",
            f"Definition: {pattern['one_sentence_definition']}",
            f"Core question: {pattern['core_question']}",
            "Research logic: " + "; ".join(pattern["research_logic"]),
            "Input signals: " + "; ".join(pattern["input_signals"]),
            "Best for: " + "; ".join(pattern["best_for"]),
            "Avoid when: " + "; ".join(pattern["avoid_when"]),
            "Pattern steps: " + " -> ".join(pattern["pattern_steps"]),
            "Output schema: " + "; ".join(pattern["output_schema"]),
            "Example questions: " + "; ".join(pattern["example_questions"]),
            "Failure modes: " + "; ".join(pattern["failure_modes"]),
            "Critique questions: " + "; ".join(pattern["critique_questions"]),
        ]
        docs.append(
            make_doc(
                doc_id=f"pattern::{pattern['id']}",
                title=pattern["display_name"],
                doc_type="thinking_pattern",
                text="\n".join(parts),
                metadata={
                    "pattern_id": pattern["id"],
                    "source_level": pattern["source_level"],
                    "source_scientists": pattern["source_scientists"],
                },
            )
        )
    return docs


def main():
    docs = []
    docs.extend(build_deep_case_docs())
    docs.extend(build_physics_index_docs())
    docs.extend(build_pattern_docs())

    jsonl_path = OUT / "rag_corpus.jsonl"
    json_path = OUT / "rag_corpus.json"
    jsonl_path.write_text(
        "\n".join(json.dumps(doc, ensure_ascii=False) for doc in docs),
        encoding="utf-8",
    )
    json_path.write_text(json.dumps(docs, ensure_ascii=False, indent=2), encoding="utf-8")

    stats = {
        "document_count": len(docs),
        "doc_type_counts": {},
        "source_files": [
            str(PHASE1 / "scientist_cases.json"),
            str(PHASE1 / "physics_nobel_60_reading_index.json"),
            str(PHASE2 / "thinking_patterns.json"),
        ],
    }
    for doc in docs:
        stats["doc_type_counts"][doc["doc_type"]] = stats["doc_type_counts"].get(doc["doc_type"], 0) + 1
    (OUT / "rag_corpus_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Built RAG corpus with {len(docs)} documents.")


if __name__ == "__main__":
    main()

