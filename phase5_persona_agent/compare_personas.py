import argparse
import json
import pathlib

from persona_agent import build_persona_report, persona_report_to_markdown, safe_filename


BASE = pathlib.Path(__file__).resolve().parent
DEFAULT_MODES = ["feynman", "goodenough", "doudna", "kariko", "curie", "einstein"]


def compare(problem, modes):
    reports = [build_persona_report(problem, mode=mode) for mode in modes]
    return {
        "research_problem": problem,
        "modes": modes,
        "comparison": [
            {
                "mode": report["selected_persona"]["id"],
                "scientist": report["selected_persona"]["display_name"],
                "thinking_style": report["selected_persona"]["thinking_style"],
                "guiding_questions": report["selected_persona"]["question_bias"],
                "first_hypothesis": report["persona_hypotheses"][0]["hypothesis"],
                "extra_control": report["persona_experiments"][0]["extra_control"],
            }
            for report in reports
        ],
    }


def comparison_to_markdown(result):
    lines = [
        "# Persona Comparison",
        "",
        f"Research problem: {result['research_problem']}",
        "",
        "| Mode | Scientist | Thinking style | First hypothesis | Extra control |",
        "|---|---|---|---|---|",
    ]
    for item in result["comparison"]:
        lines.append(
            f"| `{item['mode']}` | {item['scientist']} | {item['thinking_style']} | {item['first_hypothesis']} | {item['extra_control']} |"
        )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Compare multiple ScientistMind personas.")
    parser.add_argument("problem", nargs="*", help="Research problem")
    parser.add_argument("--modes", nargs="*", default=DEFAULT_MODES)
    parser.add_argument("--save", action="store_true")
    args = parser.parse_args()

    problem = " ".join(args.problem) if args.problem else "How can we improve the lifetime of perovskite solar cells?"
    result = compare(problem, args.modes)
    print(json.dumps(result, ensure_ascii=False, indent=2))

    if args.save:
        out_dir = BASE / "outputs"
        out_dir.mkdir(exist_ok=True)
        stem = safe_filename(problem) + "__persona_comparison"
        (out_dir / f"{stem}.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        (out_dir / f"{stem}.md").write_text(comparison_to_markdown(result), encoding="utf-8")


if __name__ == "__main__":
    main()

