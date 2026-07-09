import argparse
import json
import pathlib
import re
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]
PHASE3 = ROOT / "phase3_rag_prototype"
sys.path.insert(0, str(PHASE3))

from research_assistant import build_analysis_packet  # noqa: E402


DOMAIN_KEYWORDS = {
    "battery_materials": ["battery", "cathode", "anode", "electrode", "lithium", "sodium-ion", "energy density", "电池", "锂", "正极", "负极", "枝晶", "锂金属"],
    "solar_materials": ["perovskite", "solar", "photovoltaic", "stability", "lifetime", "semiconductor", "defect", "recombination", "device", "钙钛矿", "太阳能", "光伏", "寿命", "湿度", "稳定"],
    "catalysis": ["catalyst", "catalysis", "co2 reduction", "selectivity", "active site"],
    "bioengineering": ["crispr", "cas9", "gene", "protein", "enzyme", "rna", "mrna", "cell", "基因", "蛋白", "酶", "递送", "炎症", "表达"],
    "measurement_physics": ["detector", "measurement", "signal", "gravitational", "precision", "resolution"],
    "theory_physics": ["theory", "model", "assumption", "quantum", "disorder", "fluctuation"],
    "general_research": [],
}


DOMAIN_OUTPUTS = {
    "battery_materials": {
        "domain_description": "Electrochemical materials research focused on structure, redox behavior, transport, stability, and practical cell metrics.",
        "key_questions": [
            "Which component limits energy density: cathode, anode, electrolyte, or interface?",
            "Is the target improvement constrained by thermodynamics, kinetics, or degradation?",
            "Can the proposed material be synthesized and tested in a realistic cell configuration?",
        ],
        "bottlenecks": [
            "Cathode redox voltage and reversible ion capacity may limit energy density.",
            "Structural instability, cation mixing, or electrolyte reactivity may reduce cycle life.",
            "A single-material improvement may trade off safety, cost, or rate capability.",
        ],
        "hypotheses": [
            "A modified layered cathode structure can increase usable redox capacity without triggering irreversible phase change.",
            "Interface or coating design can suppress electrolyte attack while preserving ion transport.",
            "Dopant or composition tuning can reduce structural disorder and improve long-cycle stability.",
        ],
        "experiments": [
            "Synthesize a small candidate series and compare crystal structure before and after cycling.",
            "Measure charge-discharge curves, rate capability, and capacity retention under matched conditions.",
            "Use XRD, XPS, SEM/TEM, and impedance spectroscopy to connect performance changes to mechanism.",
        ],
        "metrics": ["specific capacity", "average voltage", "energy density", "capacity retention", "Coulombic efficiency"],
        "risks": ["Limited synthesis feasibility", "Electrolyte incompatibility", "Short-cycle improvement that fails under long cycling"],
    },
    "solar_materials": {
        "domain_description": "Photovoltaic materials research focused on efficiency, degradation pathways, interfaces, defects, and operational stability.",
        "key_questions": [
            "Is the dominant degradation pathway in the bulk, interface, contact, or encapsulation layer?",
            "Does the proposed modification improve lifetime without sacrificing efficiency?",
            "Can accelerated aging results predict real operational stability?",
        ],
        "bottlenecks": [
            "Perovskite degradation may originate from moisture, oxygen, heat, light, ion migration, or interface reactions.",
            "Lifetime improvement requires separating bulk instability from interface/contact instability.",
            "Short-term efficiency gains may not translate into long-term operational stability, especially when defect-assisted recombination remains unresolved.",
        ],
        "hypotheses": [
            "Interface passivation can reduce defect-assisted ion migration and slow operational degradation.",
            "Composition engineering can improve lattice stability under heat and illumination.",
            "Reducing defect-assisted recombination through interface or transport-layer modification can improve semiconductor device performance and stability.",
        ],
        "experiments": [
            "Run accelerated aging under controlled humidity, heat, light, and bias conditions.",
            "Compare pristine and aged devices using PL, TRPL, XRD, impedance, and J-V hysteresis measurements.",
            "Test passivation or encapsulation variants against a common baseline device stack, using recombination-sensitive characterization.",
        ],
        "metrics": ["T80 lifetime", "power conversion efficiency", "J-V hysteresis", "defect density", "retained performance"],
        "risks": ["Accelerated aging may not map to field lifetime", "Passivation may improve stability but reduce charge transport", "Batch variation can mask mechanism"],
    },
    "bioengineering": {
        "domain_description": "Bioengineering research focused on programmable molecular systems, delivery, specificity, toxicity, expression, and biological context.",
        "key_questions": [
            "What is the controllable molecular variable?",
            "Does the mechanism remain valid in the target biological context?",
            "What safety, off-target, or immune-response constraints define success?",
        ],
        "bottlenecks": [
            "The biological system may fail because of delivery, specificity, toxicity, immune recognition, or context dependence.",
            "A mechanism that works in vitro may not transfer cleanly into cells or organisms.",
            "Programmability must be balanced against off-target effects and safety boundaries.",
        ],
        "hypotheses": [
            "A controllable molecular variable can redirect the natural mechanism toward the desired target.",
            "A minimal engineered system can preserve core function while reducing unwanted interactions.",
            "Chemical or sequence-level modification can reduce immune/toxic response while preserving activity.",
        ],
        "experiments": [
            "Identify the programmable variable and test a small design library.",
            "Measure target activity, off-target activity, toxicity, and expression under matched conditions.",
            "Validate mechanism with perturbation controls and orthogonal readouts.",
        ],
        "metrics": ["target activity", "specificity", "off-target rate", "toxicity", "expression level"],
        "risks": ["In vitro success may not transfer in vivo", "Off-target effects may dominate", "Delivery and immune response may confound mechanism"],
    },
    "catalysis": {
        "domain_description": "Catalysis research focused on active-site structure, reaction pathways, selectivity, activity, durability, and mechanism-linked controls.",
        "key_questions": [
            "Which active site or intermediate controls selectivity?",
            "Is performance limited by binding energy, charge transfer, mass transport, or competing reactions?",
            "Can the proposed catalyst design improve selectivity without sacrificing activity or durability?",
        ],
        "bottlenecks": [
            "CO2 reduction selectivity may be limited by competing hydrogen evolution or unstable intermediates.",
            "Active-site identity and local environment may be unclear.",
            "High initial selectivity may disappear under long-term operation.",
        ],
        "hypotheses": [
            "Tuning the active site mechanism through coordination environment design can stabilize the desired CO2 reduction intermediate and improve selectivity.",
            "Interface or electrolyte engineering can suppress competing hydrogen evolution while preserving CO2 transport.",
            "Operando characterization can reveal whether the active site changes during reaction and causes selectivity loss.",
        ],
        "experiments": [
            "Synthesize a small catalyst series with controlled active-site structure and compare CO2 reduction selectivity.",
            "Define a selectivity metric and measure product distribution, Faradaic efficiency, current density, and stability under matched conditions.",
            "Use operando spectroscopy plus control experiments to connect active-site changes to selectivity.",
        ],
        "metrics": ["Faradaic efficiency", "product selectivity", "current density", "active-site stability", "turnover frequency"],
        "risks": ["Apparent selectivity may come from mass transport differences", "Active-site reconstruction may invalidate ex situ characterization", "Improved selectivity may reduce activity"],
    },
    "measurement_physics": {
        "domain_description": "Experimental physics research focused on measurement bottlenecks, instrumentation, signal extraction, calibration, and systematic error control.",
        "key_questions": [
            "What capability is currently missing: sensitivity, resolution, bandwidth, or calibration?",
            "What is the strongest alternative explanation for the signal?",
            "Can independent channels or controls reduce false positives?",
        ],
        "bottlenecks": [
            "The key phenomenon may be hidden by sensitivity, resolution, noise, calibration, or systematic error limits.",
            "A detector improvement is only scientifically useful if it distinguishes a real signal from artefacts.",
            "Signal extraction may require better controls and independent confirmation.",
        ],
        "hypotheses": [
            "A new measurement architecture can improve signal-to-noise enough to access the hidden regime.",
            "Calibration against known standards can separate physical signal from instrument artefact.",
            "Multiple independent channels can make the observation more robust.",
        ],
        "experiments": [
            "Define the target signal size and dominant noise sources.",
            "Build or simulate a measurement setup with calibration and blind control tests.",
            "Compare candidate detector designs by sensitivity, stability, and false-positive rate.",
        ],
        "metrics": ["sensitivity", "signal-to-noise ratio", "false positive rate", "resolution", "calibration error"],
        "risks": ["Systematic error may mimic the target signal", "Calibration may be insufficient", "Improved sensitivity may increase false positives"],
    },
    "theory_physics": {
        "domain_description": "Theory-focused research that builds compact models, clarifies assumptions, and derives testable predictions.",
        "key_questions": [
            "Which assumption can be removed or changed?",
            "What prediction distinguishes this model from existing alternatives?",
            "Where does the model fail?",
        ],
        "bottlenecks": [
            "The current explanation may rely on hidden assumptions or too many free parameters.",
            "A model is useful only if it produces predictions that differ from alternatives.",
            "The theory must specify its valid regime and failure conditions.",
        ],
        "hypotheses": [
            "A simpler model can explain the phenomenon by changing one core assumption.",
            "A symmetry, conservation law, or scaling argument can reduce the model complexity.",
            "A decisive prediction can distinguish the new model from the baseline explanation.",
        ],
        "experiments": [
            "List assumptions and derive at least one testable consequence.",
            "Compare predictions against known observations or benchmark datasets.",
            "Identify a measurement or simulation where competing models diverge.",
        ],
        "metrics": ["predictive accuracy", "number of free parameters", "falsifiability", "scope of explanation", "fit to known constraints"],
        "risks": ["Model may be elegant but underconstrained", "Predictions may not be experimentally accessible", "Scope may be overstated"],
    },
    "general_research": {
        "domain_description": "Early-stage research planning where the main task is to narrow a broad idea into a testable project.",
        "key_questions": [
            "What is the smallest testable version of the idea?",
            "What baseline makes success meaningful?",
            "What can be completed within the available time and resources?",
        ],
        "bottlenecks": [
            "The research question may be too broad to test directly.",
            "The key variable and success metric may be unclear.",
            "The first experiment must be small enough to complete quickly but informative enough to guide the next step.",
        ],
        "hypotheses": [
            "A narrower subproblem can reveal the most important mechanism.",
            "A baseline comparison can expose whether the proposed direction adds value.",
            "A small pilot dataset or experiment can make the project evaluable.",
        ],
        "experiments": [
            "Define a minimum viable research question.",
            "Collect a small baseline dataset or reproduce one known result.",
            "Compare one proposed method against one simple baseline.",
        ],
        "metrics": ["novelty", "plausibility", "testability", "insightfulness", "completion risk"],
        "risks": ["Scope creep", "No measurable baseline", "Data or experiment unavailable within project timeline"],
    },
}

QUALITY_WEIGHTS = {
    "novelty": 0.25,
    "plausibility": 0.25,
    "testability": 0.30,
    "insightfulness": 0.20,
}


def detect_domain(problem):
    text = problem.lower()
    best_domain = "general_research"
    best_score = 0
    for domain, keywords in DOMAIN_KEYWORDS.items():
        score = sum(1 for keyword in keywords if keyword in text)
        if score > best_score:
            best_domain = domain
            best_score = score
    return best_domain


def score_hypothesis(hypothesis, domain):
    text = hypothesis.lower()
    novelty = 3
    plausibility = 4
    testability = 4
    insightfulness = 3

    mechanism_terms = ["mechanism", "interface", "structure", "defect", "signal", "specificity", "model", "calibration"]
    intervention_terms = ["passivation", "engineering", "modification", "coating", "minimal", "composition", "architecture"]

    if any(term in text for term in intervention_terms):
        novelty += 1
    if any(term in text for term in mechanism_terms):
        insightfulness += 1
    if domain in {"solar_materials", "battery_materials", "bioengineering", "measurement_physics"}:
        testability += 1
    if "can" in text and ("improve" in text or "reduce" in text or "increase" in text):
        plausibility += 1

    scores = {
        "novelty": min(novelty, 5),
        "plausibility": min(plausibility, 5),
        "testability": min(testability, 5),
        "insightfulness": min(insightfulness, 5),
    }
    weighted = sum(scores[key] * QUALITY_WEIGHTS[key] for key in QUALITY_WEIGHTS)
    return {
        **scores,
        "overall": round(weighted, 2),
    }


def extract_retrieval_sources(packet):
    return [
        {
            "title": item["title"],
            "doc_type": item["doc_type"],
            "score": item["score"],
            "bm25_score": item.get("bm25_score"),
            "vector_score": item.get("vector_score"),
            "retrieval_sources": item.get("retrieval_sources", []),
            "matched_terms": item.get("matched_terms", []),
            "sources": item.get("sources", []),
        }
        for item in packet["retrieved_context"][:6]
    ]


def build_problem_analysis(problem, domain, packet):
    patterns = packet["selected_patterns"]
    return {
        "research_problem": problem,
        "detected_domain": domain,
        "recommended_patterns": [
            {
                "id": pattern["pattern_id"],
                "name": pattern["display_name"],
                "chinese_name": pattern["chinese_name"],
                "core_question": pattern["core_question"],
                "matched_keywords": pattern["matched_keywords"],
            }
            for pattern in patterns
        ],
        "problem_decomposition": [
            "Define the target outcome and measurable success criterion.",
            "Identify the dominant bottleneck or repeated failure pattern.",
            "Translate the bottleneck into 2-3 testable mechanism hypotheses.",
            "Design a minimal validation plan before broad optimization.",
        ],
        "key_bottlenecks": DOMAIN_OUTPUTS[domain]["bottlenecks"],
        "domain_description": DOMAIN_OUTPUTS[domain]["domain_description"],
        "key_research_questions": DOMAIN_OUTPUTS[domain]["key_questions"],
        "initial_assumptions": [
            "The user wants research ideation rather than a final literature review.",
            "The answer should prioritize testable hypotheses over broad brainstorming.",
            "The project should remain feasible for a 6-10 week undergraduate research timeline.",
        ],
        "retrieval_summary": extract_retrieval_sources(packet),
    }


def generate_hypotheses(domain, packet):
    domain_pack = DOMAIN_OUTPUTS[domain]
    selected_patterns = packet["selected_patterns"]
    pattern_ids = [p["pattern_id"] for p in selected_patterns]
    hypotheses = []
    for idx, hypothesis in enumerate(domain_pack["hypotheses"], 1):
        inspired_by = pattern_ids[(idx - 1) % len(pattern_ids)] if pattern_ids else "research_reasoning_case"
        hypotheses.append(
            {
                "id": f"H{idx}",
                "hypothesis": hypothesis,
                "inspired_by_pattern": inspired_by,
                "why_it_matters": domain_pack["bottlenecks"][(idx - 1) % len(domain_pack["bottlenecks"])],
                "minimum_evidence_needed": "A controlled comparison showing mechanism-linked improvement over baseline.",
                "quality_score": score_hypothesis(hypothesis, domain),
            }
        )
    return hypotheses


def plan_experiments(domain, hypotheses):
    domain_pack = DOMAIN_OUTPUTS[domain]
    plans = []
    for idx, hypothesis in enumerate(hypotheses):
        plans.append(
            {
                "hypothesis_id": hypothesis["id"],
                "experiment": domain_pack["experiments"][idx % len(domain_pack["experiments"])],
                "controls": [
                    "Baseline condition",
                    "Negative or untreated control",
                    "Replicate samples or repeated measurements",
                ],
                "expected_observation": "If the hypothesis is correct, the target metric should improve while the mechanism readout changes in the predicted direction.",
                "falsification_signal": "If performance changes without mechanism evidence, or mechanism changes without performance benefit, the hypothesis should be revised.",
                "estimated_effort": "1-2 weeks for a pilot test after setup.",
                "required_resources": infer_required_resources(domain),
            }
        )
    return plans


def infer_required_resources(domain):
    resources = {
        "battery_materials": ["candidate material samples", "coin-cell or half-cell setup", "electrochemical tester", "structural characterization"],
        "solar_materials": ["baseline device stack", "aging chamber or controlled stress setup", "J-V tester", "optical/structural characterization"],
        "bioengineering": ["construct or molecule library", "cell-free or cell assay", "activity readout", "toxicity/off-target assay"],
        "catalysis": ["controlled catalyst series", "electrochemical cell or reactor", "product analysis", "operando or post-reaction characterization"],
        "measurement_physics": ["detector or simulation model", "calibration source", "noise model", "control measurement"],
        "theory_physics": ["baseline model", "benchmark data or known limits", "simulation or analytic derivation", "comparison metric"],
        "general_research": ["small dataset or baseline experiment", "evaluation rubric", "simple baseline method"],
    }
    return resources.get(domain, resources["general_research"])


def plan_evaluation(domain):
    metrics = DOMAIN_OUTPUTS[domain]["metrics"]
    return {
        "primary_metrics": metrics[:3],
        "secondary_metrics": metrics[3:],
        "scoring_rubric": {
            "novelty": "Does the hypothesis go beyond a standard optimization suggestion?",
            "plausibility": "Is it consistent with known mechanisms and retrieved cases?",
            "testability": "Can it be tested with a clear experiment and measurable outcome?",
            "insightfulness": "Does it reveal a mechanism, not just a parameter tweak?",
        },
        "suggested_comparison": ["Baseline GPT answer", "RAG-only answer", "ScientistMind-Agent answer"],
    }


def analyze_risks(domain, hypotheses):
    domain_pack = DOMAIN_OUTPUTS[domain]
    return {
        "domain_risks": domain_pack["risks"],
        "hypothesis_specific_risks": [
            {
                "hypothesis_id": item["id"],
                "risk": "The hypothesis may improve an output metric without proving the proposed mechanism.",
                "mitigation": "Add at least one mechanism-specific readout and one competing explanation control.",
            }
            for item in hypotheses
        ],
        "project_risks": [
            "Scope may expand beyond a 6-10 week project.",
            "RAG context may retrieve analogical cases that are useful but not domain-specific enough.",
            "Without real LLM generation, current hypotheses are structured seeds rather than polished scientific proposals.",
        ],
    }


def build_timeline(domain):
    return [
        {
            "week": "1",
            "goal": "Refine research question and baseline metrics.",
            "deliverable": "One-page problem framing and success criteria.",
        },
        {
            "week": "2",
            "goal": "Collect focused literature/case evidence and finalize hypotheses.",
            "deliverable": "Ranked hypothesis table with evidence links.",
        },
        {
            "week": "3-4",
            "goal": "Run pilot experiment, simulation, or structured analysis.",
            "deliverable": "Baseline result plus first mechanism readout.",
        },
        {
            "week": "5",
            "goal": "Compare hypotheses and revise experiment plan.",
            "deliverable": "Evaluation table using novelty/plausibility/testability/insightfulness.",
        },
        {
            "week": "6",
            "goal": "Prepare demo and report.",
            "deliverable": "ScientistMind-Agent generated report and human-reviewed findings.",
        },
    ]


def build_agent_report(problem):
    packet = build_analysis_packet(problem, top_k=8)
    domain = detect_domain(problem)
    analysis = build_problem_analysis(problem, domain, packet)
    hypotheses = generate_hypotheses(domain, packet)
    experiments = plan_experiments(domain, hypotheses)
    evaluation = plan_evaluation(domain)
    risks = analyze_risks(domain, hypotheses)
    timeline = build_timeline(domain)
    return {
        "agent_name": "ScientistMind-Agent v1",
        "problem_analyzer": analysis,
        "hypothesis_generator": hypotheses,
        "experiment_planner": experiments,
        "evaluation_planner": evaluation,
        "risk_analyzer": risks,
        "project_timeline": timeline,
        "llm_prompt_for_full_answer": packet["llm_prompt"],
    }


def report_to_markdown(report):
    analysis = report["problem_analyzer"]
    lines = [
        f"# {report['agent_name']} Report",
        "",
        f"## Research Problem",
        "",
        analysis["research_problem"],
        "",
        "## Problem Analyzer",
        "",
        f"- Detected domain: `{analysis['detected_domain']}`",
        "- Recommended patterns:",
    ]
    for pattern in analysis["recommended_patterns"]:
        lines.append(f"  - {pattern['chinese_name']} / {pattern['name']}: {pattern['core_question']}")
    lines.extend(["", "Problem decomposition:"])
    for item in analysis["problem_decomposition"]:
        lines.append(f"- {item}")

    lines.extend(["", "Retrieved context:"])
    for source in analysis["retrieval_summary"]:
        lines.append(f"- {source['title']} ({source['doc_type']}, score={source['score']})")

    lines.extend(["", "## Hypothesis Generator", ""])
    for item in report["hypothesis_generator"]:
        lines.extend(
            [
                f"### {item['id']}",
                "",
                f"- Hypothesis: {item['hypothesis']}",
                f"- Inspired by: `{item['inspired_by_pattern']}`",
                f"- Why it matters: {item['why_it_matters']}",
                f"- Minimum evidence: {item['minimum_evidence_needed']}",
                f"- Quality score: {item['quality_score']['overall']} / 5",
                "",
            ]
        )

    lines.extend(["## Experiment Planner", ""])
    for item in report["experiment_planner"]:
        lines.extend(
            [
                f"### {item['hypothesis_id']}",
                "",
                f"- Experiment: {item['experiment']}",
                f"- Controls: {'; '.join(item['controls'])}",
                f"- Expected observation: {item['expected_observation']}",
                f"- Falsification signal: {item['falsification_signal']}",
                f"- Estimated effort: {item['estimated_effort']}",
                f"- Required resources: {'; '.join(item['required_resources'])}",
                "",
            ]
        )

    evaluation = report["evaluation_planner"]
    lines.extend(
        [
            "## Evaluation Planner",
            "",
            f"- Primary metrics: {'; '.join(evaluation['primary_metrics'])}",
            f"- Secondary metrics: {'; '.join(evaluation['secondary_metrics'])}",
            f"- Suggested comparison: {'; '.join(evaluation['suggested_comparison'])}",
            "",
            "Scoring rubric:",
        ]
    )
    for key, value in evaluation["scoring_rubric"].items():
        lines.append(f"- {key}: {value}")

    lines.extend(["", "## Risk Analyzer", ""])
    for item in report["risk_analyzer"]["domain_risks"]:
        lines.append(f"- {item}")

    lines.extend(["", "## Project Timeline", ""])
    for item in report["project_timeline"]:
        lines.append(f"- Week {item['week']}: {item['goal']} Deliverable: {item['deliverable']}")
    return "\n".join(lines)


def safe_filename(text):
    stem = re.sub(r"[^A-Za-z0-9\u4e00-\u9fff]+", "_", text).strip("_")
    return stem[:80] or "scientist_agent_report"


def main():
    parser = argparse.ArgumentParser(description="Run ScientistMind-Agent v1 on a research problem.")
    parser.add_argument("problem", nargs="*", help="Research problem")
    parser.add_argument("--save", action="store_true", help="Save JSON and Markdown reports")
    args = parser.parse_args()

    problem = " ".join(args.problem) if args.problem else "How can we improve the lifetime of perovskite solar cells?"
    report = build_agent_report(problem)
    print(json.dumps(report, ensure_ascii=False, indent=2))

    if args.save:
        out_dir = pathlib.Path(__file__).resolve().parent / "outputs"
        out_dir.mkdir(exist_ok=True)
        stem = safe_filename(problem)
        (out_dir / f"{stem}.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        (out_dir / f"{stem}.md").write_text(report_to_markdown(report), encoding="utf-8")


if __name__ == "__main__":
    main()
