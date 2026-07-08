import argparse
import json
import pathlib
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]
PHASE4 = ROOT / "phase4_scientist_agent"
sys.path.insert(0, str(PHASE4))

from scientist_agent import build_agent_report, safe_filename  # noqa: E402
from auto_router import route_research_problem  # noqa: E402


BASE = pathlib.Path(__file__).resolve().parent


def load_personas():
    with open(BASE / "personas.json", encoding="utf-8") as f:
        return {item["id"]: item for item in json.load(f)}


def choose_persona(problem, requested_mode=None):
    personas = load_personas()
    if requested_mode:
        mode = requested_mode.lower()
        if mode not in personas:
            raise ValueError(f"Unknown persona mode: {requested_mode}. Available: {', '.join(personas)}")
        return personas[mode]

    route = route_research_problem(problem)
    return personas[route["selected_persona_id"]]


def persona_reframe(problem, persona):
    return {
        "persona": persona["display_name"],
        "mode": persona["id"],
        "thinking_style": persona["thinking_style"],
        "reframed_problem": f"Using {persona['display_name']}'s style, treat the problem as: {persona['output_signature']}",
        "guiding_questions": persona["question_bias"],
        "core_moves": persona["core_moves"],
    }


def adapt_hypotheses(base_hypotheses, persona):
    adapted = []
    for item in base_hypotheses:
        adapted.append(
            {
                **item,
                "persona_lens": persona["chinese_name"],
                "persona_adaptation": persona["hypothesis_bias"],
                "persona_question": persona["question_bias"][(int(item["id"][1:]) - 1) % len(persona["question_bias"])],
            }
        )
    return adapted


def adapt_experiments(base_experiments, persona):
    adapted = []
    for item in base_experiments:
        adapted.append(
            {
                **item,
                "persona_experiment_bias": persona["experiment_bias"],
                "extra_control": choose_extra_control(persona["id"]),
            }
        )
    return adapted


def choose_extra_control(persona_id):
    controls = {
        "feynman": "Add a simple-model baseline and one observation that would falsify it.",
        "goodenough": "Add structure-property characterization before and after performance testing.",
        "doudna": "Add specificity and off-target controls.",
        "kariko": "Add before-after comparison focused on the repeated failure barrier.",
        "curie": "Add repeated measurement, background subtraction, and contamination controls.",
        "einstein": "Add a test of the principle-level prediction against a competing principle.",
    }
    return controls.get(persona_id, "Add a clear baseline and falsification control.")


def build_persona_report(problem, mode=None):
    persona = choose_persona(problem, mode)
    route = route_research_problem(problem)
    base_report = build_agent_report(problem)
    return {
        "agent_name": "ScientistMind Persona Agent v1",
        "auto_routing": route,
        "selected_persona": persona,
        "persona_reframe": persona_reframe(problem, persona),
        "base_problem_analyzer": base_report["problem_analyzer"],
        "persona_hypotheses": adapt_hypotheses(base_report["hypothesis_generator"], persona),
        "persona_experiments": adapt_experiments(base_report["experiment_planner"], persona),
        "evaluation_planner": base_report["evaluation_planner"],
        "risk_analyzer": base_report["risk_analyzer"],
        "project_timeline": base_report["project_timeline"],
        "base_llm_prompt": base_report["llm_prompt_for_full_answer"],
        "persona_llm_prompt": build_persona_prompt(problem, persona, base_report),
    }


def build_persona_prompt(problem, persona, base_report):
    questions = "\n".join(f"- {q}" for q in persona["question_bias"])
    moves = "\n".join(f"- {m}" for m in persona["core_moves"])
    hypotheses = "\n".join(f"- {h['hypothesis']}" for h in base_report["hypothesis_generator"])
    return (
        f"You are ScientistMind Persona Agent using {persona['display_name']} mode.\n\n"
        f"Research problem:\n{problem}\n\n"
        f"Thinking style: {persona['thinking_style']}\n\n"
        f"Core moves:\n{moves}\n\n"
        f"Guiding questions:\n{questions}\n\n"
        f"Base hypotheses:\n{hypotheses}\n\n"
        "Rewrite the research plan so that it follows this persona's scientific reasoning style. "
        "Keep the answer testable and include experiments, evaluation metrics, risks, and falsification criteria."
    )


def persona_report_to_markdown(report):
    persona = report["selected_persona"]
    lines = [
        f"# {report['agent_name']}",
        "",
        f"## Persona",
        "",
        f"- Mode: `{persona['id']}`",
        f"- Scientist: {persona['display_name']}",
        f"- 中文名：{persona['chinese_name']}",
        f"- Thinking style: {persona['thinking_style']}",
        "",
        "## Persona Reframe",
        "",
        report["persona_reframe"]["reframed_problem"],
        "",
        "Guiding questions:",
    ]
    for q in persona["question_bias"]:
        lines.append(f"- {q}")

    analyzer = report["base_problem_analyzer"]
    lines.extend(
        [
            "",
            "## Base Problem Analysis",
            "",
            f"- Research problem: {analyzer['research_problem']}",
            f"- Detected domain: `{analyzer['detected_domain']}`",
            "- Recommended patterns:",
        ]
    )
    for pattern in analyzer["recommended_patterns"]:
        lines.append(f"  - {pattern['chinese_name']} / {pattern['name']}")

    lines.extend(["", "## Persona Hypotheses", ""])
    for item in report["persona_hypotheses"]:
        lines.extend(
            [
                f"### {item['id']}",
                "",
                f"- Hypothesis: {item['hypothesis']}",
                f"- Persona adaptation: {item['persona_adaptation']}",
                f"- Persona question: {item['persona_question']}",
                f"- Quality score: {item['quality_score']['overall']} / 5",
                "",
            ]
        )

    lines.extend(["## Persona Experiments", ""])
    for item in report["persona_experiments"]:
        lines.extend(
            [
                f"### {item['hypothesis_id']}",
                "",
                f"- Experiment: {item['experiment']}",
                f"- Persona experiment bias: {item['persona_experiment_bias']}",
                f"- Extra control: {item['extra_control']}",
                "",
            ]
        )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Run ScientistMind Persona Agent.")
    parser.add_argument("problem", nargs="*", help="Research problem")
    parser.add_argument("--mode", help="Persona mode, e.g. feynman/goodenough/doudna/kariko/curie/einstein")
    parser.add_argument("--save", action="store_true", help="Save JSON and Markdown reports")
    args = parser.parse_args()

    problem = " ".join(args.problem) if args.problem else "How can we improve the lifetime of perovskite solar cells?"
    report = build_persona_report(problem, mode=args.mode)
    print(json.dumps(report, ensure_ascii=False, indent=2))

    if args.save:
        out_dir = BASE / "outputs"
        out_dir.mkdir(exist_ok=True)
        stem = safe_filename(problem) + f"__{report['selected_persona']['id']}"
        (out_dir / f"{stem}.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        (out_dir / f"{stem}.md").write_text(persona_report_to_markdown(report), encoding="utf-8")


if __name__ == "__main__":
    main()
