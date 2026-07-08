---
name: scientistmind
description: Use ScientistMind-Agent to analyze research problems with scientist-inspired thinking patterns, RAG evidence, persona routing, hypothesis generation, experiment planning, and evaluation.
---

# ScientistMind Skill

Use this skill when the user wants help with research problem analysis, hypothesis generation, experiment planning, scientist persona reasoning, or AI4Science-style summer research project demonstrations.

## Core Workflow

1. Restate the research problem clearly.
2. Detect the problem nature and domain.
3. Select suitable scientist thinking patterns.
4. Retrieve relevant ScientistMind RAG evidence.
5. Generate mechanism-oriented hypotheses.
6. Design experiments, controls, metrics, and risks.
7. Optionally compare multiple scientist personas.

## Recommended Local Modules

- `phase5_persona_agent/auto_router.py`: automatically chooses research nature, persona, and thinking patterns.
- `phase5_persona_agent/persona_agent.py`: generates persona-guided research plans.
- `phase5_persona_agent/compare_personas.py`: compares multiple scientist personas.
- `phase4_scientist_agent/scientist_agent.py`: generates the main research analysis, hypotheses, experiments, metrics, risks, and timeline.
- `phase3_rag_prototype/research_assistant.py`: builds RAG evidence packets.
- `streamlit_app/app.py`: interactive demo interface.

## Streamlit Demo

Run:

```powershell
python streamlit_app/run_app.py
```

Then open:

```text
http://localhost:8501
```

## Suggested Output Structure

When answering a research problem, include:

- detected domain
- selected persona
- selected thinking patterns
- problem decomposition
- key bottlenecks
- hypotheses
- experiments and controls
- evaluation metrics
- risks
- timeline
- limitations

## Important Caveat

ScientistMind-Agent is a research planning assistant. It can generate structured hypotheses and experiment plans, but its outputs should be reviewed by domain experts before being treated as scientific conclusions.
