import json
import pathlib
import sys
from html import escape
from typing import Any


APP_DIR = pathlib.Path(__file__).resolve().parent
VENDOR = APP_DIR / ".vendor"
if VENDOR.exists():
    sys.path.insert(0, str(VENDOR))

import streamlit as st

try:
    import pandas as pd
except Exception:
    pd = None


ROOT = pathlib.Path(__file__).resolve().parents[1]
PHASE_DIRS = [
    ROOT / "phase5_persona_agent",
    ROOT / "phase4_scientist_agent",
    ROOT / "phase3_rag_prototype",
    ROOT / "phase2_thinking_patterns",
    ROOT / "phase6_evaluation",
]

for phase_dir in PHASE_DIRS:
    sys.path.insert(0, str(phase_dir))

from auto_router import route_research_problem  # noqa: E402
from academic_ingest import accept_candidate, load_accepted, load_pending, reject_candidate  # noqa: E402
from academic_rank import ACCEPTED_PATH, PENDING_PATH  # noqa: E402
from academic_search import CONFIG_LOCAL_PATH, DEFAULT_CONFIG, append_pending, load_config, save_local_config, search_academic_sources  # noqa: E402
from build_embedding_index import DEFAULT_CORPUS_PATH, DEFAULT_INDEX_PATH, DEFAULT_META_PATH, DEFAULT_MODEL_NAME, build_index  # noqa: E402
from compare_personas import compare  # noqa: E402
from persona_agent import build_persona_report, load_personas  # noqa: E402
from research_assistant import build_analysis_packet  # noqa: E402
from scientist_agent import build_agent_report  # noqa: E402


st.set_page_config(
    page_title="ScientistMind-Agent",
    page_icon="SM",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.markdown(
    """
    <style>
    .main .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        max-width: 1320px;
    }
    h1, h2, h3 {
        letter-spacing: 0;
    }
    .hero {
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 1.2rem 1.35rem;
        background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
        margin-bottom: 1rem;
    }
    .hero-title {
        color: #0f172a;
        font-size: 1.8rem;
        font-weight: 760;
        margin-bottom: 0.25rem;
    }
    .hero-subtitle {
        color: #334155;
        font-size: 0.98rem;
        line-height: 1.6;
    }
    .section-title {
        font-size: 1.08rem;
        font-weight: 730;
        margin: 1.05rem 0 0.45rem 0;
    }
    .soft-panel {
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 0.9rem 1rem;
        background: #ffffff;
    }
    .tag {
        display: inline-block;
        border: 1px solid #d7dde6;
        border-radius: 6px;
        padding: 0.16rem 0.45rem;
        margin: 0.08rem 0.18rem 0.08rem 0;
        color: #334155;
        background: #f8fafc;
        font-size: 0.85rem;
    }
    .muted {
        color: #64748b;
        font-size: 0.9rem;
    }
    .stage-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.7rem;
        margin-top: 0.35rem;
    }
    .stage-card {
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 0.8rem 0.85rem;
        background: #ffffff;
        min-height: 118px;
    }
    .stage-kicker {
        color: #64748b;
        font-size: 0.78rem;
        font-weight: 650;
        margin-bottom: 0.24rem;
    }
    .stage-name {
        font-weight: 740;
        color: #0f172a;
        margin-bottom: 0.24rem;
    }
    .stage-desc {
        color: #475569;
        font-size: 0.88rem;
        line-height: 1.45;
    }
    .artifact-list {
        border-left: 3px solid #2563eb;
        padding-left: 0.8rem;
        color: #334155;
        line-height: 1.62;
    }
    @media (max-width: 900px) {
        .stage-grid {
            grid-template-columns: 1fr;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


DEFAULT_PROBLEM = "How can we improve the lifetime of perovskite solar cells under heat and humidity?"
PERSONA_MODES = ["auto", "feynman", "goodenough", "doudna", "kariko", "curie", "einstein"]
PAGE_OPTIONS = [
    "项目总览",
    "自动路由",
    "RAG 证据",
    "研究方案",
    "科学家人格",
    "人格对比",
    "资料进化",
    "评估结果",
    "数据库浏览",
]

PROJECT_STAGES = [
    ("阶段 1", "科学家案例库", "整理 Feynman、Goodenough、Doudna、Karikó 深度案例，并扩展 60 位物理诺奖资料索引。"),
    ("阶段 2", "思维模式库", "把科学家研究过程抽象为第一性原理、材料机制、天然机制迁移、长期异常追踪等 9 类模板。"),
    ("阶段 3", "RAG 检索", "把案例、模板和资料索引切成可检索语料，为 Agent 提供可解释的参考上下文。"),
    ("阶段 4", "Scientist Agent", "完成问题分析、假设生成、实验路线、评价指标、风险与时间线规划。"),
    ("阶段 5", "Persona Agent", "支持 Feynman、Goodenough、Doudna、Karikó、Curie、Einstein 风格切换。"),
    ("阶段 6", "评估与修正", "构建四系统比较、历史发现回放、假设生成、研究规划和鲁棒性评估。"),
]

ARTIFACTS = [
    "可运行 Streamlit 展示界面",
    "科学家案例库与物理诺奖资料索引",
    "9 类科学思维模式模板",
    "本地 RAG 检索语料与分析包",
    "Scientist Agent 与 Persona Agent",
    "自动思维方式选择器",
    "多层评估数据集与评估报告",
    "暑研报告正文与答辩提纲",
]

EVALUATION_NOTES = [
    {"层级": "四系统比较", "目的": "比较 Baseline、RAG、Scientist Agent、Persona Agent 的输出质量。", "指标": "Novelty / Plausibility / Testability / Insightfulness"},
    {"层级": "历史发现回放", "目的": "检查 Agent 是否能接近真实科学发现路径。", "指标": "关键假设命中 / 关键实验命中 / 路径相似度"},
    {"层级": "假设生成", "目的": "评估生成的研究假设是否新颖、合理、可验证、有影响。", "指标": "Novelty / Plausibility / Testability / Impact"},
    {"层级": "研究规划", "目的": "评估研究路线是否完整、逻辑清楚、风险可控、资源可行。", "指标": "Completeness / Logic / Risk / Feasibility"},
    {"层级": "鲁棒性测试", "目的": "检查中文、混合语言和误导性输入下的稳定性。", "指标": "Domain hit / Persona hit / Pattern hit / Output quality"},
]


def load_json(path: pathlib.Path, default: Any) -> Any:
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        return default


def file_sha256(path: pathlib.Path) -> str:
    import hashlib

    if not path.exists():
        return ""
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def embedding_index_status() -> dict[str, Any]:
    meta = load_json(DEFAULT_META_PATH, {})
    accepted_hash = file_sha256(ACCEPTED_PATH)
    return {
        "index_exists": DEFAULT_INDEX_PATH.exists() and DEFAULT_META_PATH.exists(),
        "document_count": meta.get("document_count", 0),
        "embedding_dim": meta.get("embedding_dim", 0),
        "includes_user_index": bool(meta.get("include_user_index")),
        "accepted_hash_matches": meta.get("accepted_user_index_sha256", "") == accepted_hash,
        "accepted_user_index_sha256": accepted_hash,
        "indexed_user_index_sha256": meta.get("accepted_user_index_sha256", ""),
    }


def stringify_cell(value: Any) -> Any:
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False)
    return value


def as_text_list(items: Any) -> list[str]:
    if not items:
        return []
    if not isinstance(items, list):
        items = [items]
    result = []
    for item in items:
        if isinstance(item, dict):
            result.append(
                str(
                    item.get("id")
                    or item.get("name")
                    or item.get("nature")
                    or item.get("type")
                    or json.dumps(item, ensure_ascii=False)
                )
            )
        else:
            result.append(str(item))
    return result


def normalize_rows(data: Any) -> list[dict[str, Any]]:
    if data is None:
        return []
    if isinstance(data, dict):
        return [{key: stringify_cell(value) for key, value in data.items()}]
    if isinstance(data, list):
        rows = []
        for item in data:
            if isinstance(item, dict):
                rows.append({key: stringify_cell(value) for key, value in item.items()})
            else:
                rows.append({"value": stringify_cell(item)})
        return rows
    return [{"value": stringify_cell(data)}]


def show_table(data: Any, height: int | None = None):
    rows = normalize_rows(data)
    if not rows:
        st.info("暂无数据")
        return
    if pd is not None:
        df = pd.DataFrame(rows).astype(str)
        kwargs = {"hide_index": True, "width": "stretch"}
        if height:
            kwargs["height"] = height
        st.dataframe(df, **kwargs)
    else:
        st.table(rows)


def show_tags(items: list[Any]):
    if not items:
        st.caption("暂无")
        return
    html = "".join(f'<span class="tag">{item}</span>' for item in items)
    st.markdown(html, unsafe_allow_html=True)


def route_pattern_labels(route: dict[str, Any]) -> list[str]:
    merged_ids = route.get("merged_pattern_ids") or []
    selected = route.get("selected_thinking_patterns") or []
    label_by_id = pattern_label_map()
    for item in selected:
        if isinstance(item, dict):
            pattern_id = item.get("pattern_id")
            label = item.get("chinese_name") or item.get("display_name") or pattern_id
            if pattern_id and label:
                label_by_id[pattern_id] = label

    pattern_ids = merged_ids or route.get("selected_pattern_ids") or route.get("selected_patterns") or []
    labels = []
    for item in pattern_ids:
        if isinstance(item, dict):
            labels.append(item.get("chinese_name") or item.get("display_name") or item.get("pattern_id") or json.dumps(item, ensure_ascii=False))
        else:
            labels.append(label_by_id.get(item, item))
    return labels


def pattern_label_map() -> dict[str, str]:
    all_patterns = load_json(ROOT / "phase2_thinking_patterns" / "thinking_patterns.json", [])
    labels = {}
    for item in all_patterns:
        if isinstance(item, dict):
            pattern_id = item.get("id")
            label = item.get("chinese_name") or item.get("display_name") or pattern_id
            if pattern_id and label:
                labels[pattern_id] = label
    return labels


def pattern_label(pattern_id: Any) -> str:
    if not pattern_id:
        return ""
    return pattern_label_map().get(str(pattern_id), str(pattern_id))


def eval_summary(data: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(data, dict):
        return {}
    summary = data.get("summary")
    if isinstance(summary, dict):
        return summary
    return data


def show_stage_grid():
    cards = []
    for stage, name, desc in PROJECT_STAGES:
        cards.append(
            '<div class="stage-card">'
            f'<div class="stage-kicker">{escape(str(stage))}</div>'
            f'<div class="stage-name">{escape(str(name))}</div>'
            f'<div class="stage-desc">{escape(str(desc))}</div>'
            "</div>"
        )
    st.markdown(f'<div class="stage-grid">{"".join(cards)}</div>', unsafe_allow_html=True)


def show_artifacts():
    items = "".join(f"<li>{item}</li>" for item in ARTIFACTS)
    st.markdown(f'<div class="artifact-list"><ul>{items}</ul></div>', unsafe_allow_html=True)


def show_list(items: list[Any]):
    if not items:
        st.caption("暂无")
        return
    for item in items:
        if isinstance(item, dict):
            text = item.get("hypothesis") or item.get("experiment") or item.get("name") or json.dumps(item, ensure_ascii=False)
        else:
            text = str(item)
        st.markdown(f"- {text}")


def section(title: str):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)


def flatten_scores(score_dict: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for method, scores in score_dict.items():
        row = {"method": method}
        if isinstance(scores, dict):
            row.update(scores)
        rows.append(row)
    return rows


def layered_summary_rows(summary: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for name, value in summary.items():
        if isinstance(value, dict):
            rows.append({"评估层": name, "样本数": value.get("count", ""), "得分": value.get("overall", "")})
        else:
            rows.append({"评估层": name, "样本数": "", "得分": value})
    return rows


def persona_options() -> list[tuple[str, str]]:
    labels = {
        "auto": "自动选择",
        "feynman": "Feynman",
        "goodenough": "Goodenough",
        "doudna": "Doudna",
        "kariko": "Karikó",
        "curie": "Curie",
        "einstein": "Einstein",
    }
    return [(mode, labels.get(mode, mode)) for mode in PERSONA_MODES]


@st.cache_data(show_spinner=False)
def cached_route(problem: str):
    return route_research_problem(problem)


@st.cache_data(show_spinner=False)
def cached_agent(problem: str):
    return build_agent_report(problem)


@st.cache_data(show_spinner=False)
def cached_persona(problem: str, mode: str):
    return build_persona_report(problem, None if mode == "auto" else mode)


@st.cache_data(show_spinner=False)
def cached_compare(problem: str):
    return compare(problem, ["feynman", "goodenough", "doudna", "kariko", "curie", "einstein"])


@st.cache_data(show_spinner=False)
def cached_rag(problem: str):
    return build_analysis_packet(problem)


@st.cache_data(show_spinner=False)
def cached_eval_files():
    return {
        "comparison": load_json(ROOT / "phase6_evaluation" / "evaluation_results.json", {}),
        "comprehensive": load_json(ROOT / "phase6_evaluation" / "comprehensive_evaluation_results.json", {}),
        "layered": load_json(ROOT / "phase6_evaluation" / "layered_evaluation_results.json", {}),
        "robustness": load_json(ROOT / "phase6_evaluation" / "robustness_evaluation_results.json", {}),
    }


def sidebar() -> tuple[str, str]:
    st.sidebar.title("ScientistMind-Agent")
    st.sidebar.caption("暑研展示界面")
    problem = st.sidebar.text_area("输入研究课题", DEFAULT_PROBLEM, height=130)
    page = st.sidebar.radio("页面", PAGE_OPTIONS, index=0)
    st.sidebar.divider()
    st.sidebar.caption("推荐演示输入")
    examples = [
        "如何提高钙钛矿太阳能电池在高温高湿下的寿命？",
        "How can synthetic mRNA reduce immune inflammation while improving protein expression?",
        "How could programmable gene editing be achieved around 2010?",
        "如何开发高选择性的 CO2 还原催化剂？",
        "如何设计更稳定的锂金属电池负极？",
    ]
    for example in examples:
        st.sidebar.code(example, language="text")
    return page, problem.strip() or DEFAULT_PROBLEM


def render_header(title: str, subtitle: str):
    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-title">{title}</div>
            <div class="hero-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def page_overview(problem: str):
    render_header(
        "ScientistMind-Agent 暑研展示",
        "从科学家案例中抽取思维模式，用 RAG 和 Agent 帮助生成更可检验的研究假设与实验方案。",
    )

    evals = cached_eval_files()
    comprehensive = evals["comprehensive"].get("summary", {})
    robustness = eval_summary(evals["robustness"])
    layered = evals["layered"].get("summary", {})
    comparison = evals["comparison"].get("aggregate_scores", {})
    patterns = load_json(ROOT / "phase2_thinking_patterns" / "thinking_patterns.json", [])
    cases = load_json(ROOT / "phase1_scientist_thinking" / "scientist_cases.json", [])

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("思维模式", len(patterns))
    col2.metric("深度案例", len(cases))
    col3.metric("综合评估", f"{comprehensive.get('passed', 0)}/{comprehensive.get('total', 0)}")
    col4.metric("鲁棒性评估", f"{robustness.get('passed', 0)}/{robustness.get('total', 0)}")

    section("当前课题")
    st.info(problem)

    route = cached_route(problem)
    section("当前课题的自动判断")
    c1, c2, c3 = st.columns(3)
    c1.metric("研究领域", route.get("detected_domain", "unknown"))
    c2.metric("建议人格", route.get("selected_persona_id", "unknown"))
    selected_pattern_count = len(
        route.get("merged_pattern_ids")
        or route.get("selected_thinking_patterns")
        or route.get("selected_pattern_ids")
        or route.get("selected_patterns")
        or []
    )
    c3.metric("思维模板数", selected_pattern_count)
    explanation = route.get("routing_explanation") or route.get("explanation") or {}
    if isinstance(explanation, dict):
        st.caption(explanation.get("summary", ""))
    else:
        st.caption(explanation)

    section("项目路线")
    show_stage_grid()

    left, right = st.columns([1.15, 0.85])
    with left:
        section("四系统比较")
        show_table(flatten_scores(comparison))
    with right:
        section("分层评估摘要")
        show_table(layered_summary_rows(layered))

    left, right = st.columns([0.9, 1.1])
    with left:
        section("最终交付物")
        show_artifacts()
    with right:
        section("项目核心命题")
        st.markdown(
            """
            本项目不试图直接“造出自动科学家”，而是验证一个更可控的 MVP：

            **科学家的研究思维可以被结构化提取，并帮助模型生成更高质量的研究假设和实验方案。**

            展示时建议按“输入课题 -> 自动路由 -> RAG 证据 -> 研究方案 -> 人格对比 -> 评估结果”的顺序演示。
            """
        )

    st.warning("历史发现回放只用于检查系统是否能接近已知科学发现路径，不等于证明系统具备真实原创发现能力。")


def page_router(problem: str):
    render_header(
        "自动路由",
        "系统会先判断研究课题的性质，再选择合适的科学家人格和思维模式。",
    )
    route = cached_route(problem)

    col1, col2, col3 = st.columns(3)
    col1.metric("检测领域", route.get("detected_domain", "unknown"))
    col2.metric("推荐人格", route.get("selected_persona_id", "unknown"))
    col3.metric("研究性质数量", len(route.get("detected_research_natures", [])))

    section("路由解释")
    explanation = route.get("routing_explanation") or route.get("explanation") or "暂无解释"
    st.write(explanation)

    left, right = st.columns(2)
    with left:
        section("检测到的研究性质")
        show_tags(route.get("detected_research_natures", []))
    with right:
        section("推荐思维模式")
        show_tags(route_pattern_labels(route))

    with st.expander("查看完整路由 JSON"):
        st.json(route)


def page_rag(problem: str):
    render_header(
        "RAG 证据链",
        "展示系统在生成研究方案前检索到的科学家案例、思维模式和上下文材料。",
    )
    packet = cached_rag(problem)

    selected_patterns = packet.get("selected_patterns", [])
    retrieved_context = packet.get("retrieved_context", [])
    retrieval_diagnostics = packet.get("retrieval_diagnostics", {})
    draft = packet.get("draft_answer", {})

    primary_diagnostics = retrieval_diagnostics.get("primary", {})
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("命中思维模式", len(selected_patterns))
    col2.metric("检索上下文", len(retrieved_context))
    col3.metric("检索模式", primary_diagnostics.get("retrieval_mode", packet.get("retrieval_mode", "hybrid")))
    col4.metric("提示词长度", len(packet.get("llm_prompt", "")))
    if primary_diagnostics.get("vector_status") == "unavailable":
        st.warning(primary_diagnostics.get("vector_error", "本地向量索引不可用，当前已回退到 BM25 检索。"))

    section("命中的思维模式")
    pattern_rows = []
    for item in selected_patterns:
        pattern_rows.append(
            {
                "模式": item.get("display_name"),
                "中文名": item.get("chinese_name"),
                "得分": item.get("score"),
                "核心问题": item.get("core_question"),
                "命中关键词": ", ".join(item.get("matched_keywords", [])),
                "推理步骤": " -> ".join(item.get("steps", [])),
            }
        )
    show_table(pattern_rows, height=260)

    section("检索到的参考材料")
    context_rows = []
    for item in retrieved_context:
        context_rows.append(
            {
                "标题": item.get("title"),
                "类型": item.get("doc_type"),
                "得分": item.get("score"),
                "来源": ", ".join(item.get("retrieval_sources", [])),
                "BM25": item.get("bm25_score"),
                "Vector": item.get("vector_score"),
                "命中词": ", ".join(item.get("matched_terms", [])),
                "摘要": item.get("excerpt", "")[:520],
            }
        )
    show_table(context_rows, height=360)

    left, right = st.columns(2)
    with left:
        section("RAG 生成的初步分析")
        if isinstance(draft, dict):
            for key, value in draft.items():
                st.markdown(f"**{key}**")
                if isinstance(value, list):
                    show_list(value)
                else:
                    st.write(value)
        else:
            st.write(draft)
    with right:
        section("证据使用说明")
        st.markdown(
            """
            RAG 模块在这里承担三个作用：

            - 从科学家案例和思维模式中找相似研究路径。
            - 给 Agent 提供可解释的参考来源，而不是直接凭空生成。
            - 把检索结果转化为后续假设生成和实验设计的结构化提示。

            当前版本默认使用 BM25 + 本地 CPU embedding 混合检索；未构建向量索引时会自动回退到 BM25。
            """
        )

    with st.expander("查看完整 LLM Prompt"):
        st.code(packet.get("llm_prompt", ""), language="text")


def page_agent(problem: str):
    render_header(
        "Scientist Agent 研究方案",
        "输出问题拆解、关键瓶颈、研究假设、实验路线、评价指标、风险与时间线。",
    )
    report = cached_agent(problem)
    analyzer = report.get("problem_analyzer", {})

    col1, col2 = st.columns([0.8, 2.2])
    col1.metric("检测领域", analyzer.get("detected_domain", "unknown"))
    col2.markdown(f"**领域描述**：{analyzer.get('domain_description', '暂无')}")

    route = cached_route(problem)
    section("从课题到方案的推理链")
    st.markdown(
        f"""
        - **课题性质**：{", ".join(as_text_list(route.get("detected_research_natures", []))) or "暂无"}
        - **推荐人格**：{route.get("selected_persona_id", "unknown")}
        - **方案生成逻辑**：先把问题拆成瓶颈，再把瓶颈转化为可证伪假设，最后为每条假设设计实验和评价指标。
        """
    )

    section("推荐思维模式")
    pattern_rows = []
    for pattern in analyzer.get("recommended_patterns", []):
        pattern_rows.append(
            {
                "模式": pattern.get("name") or pattern.get("display_name") or pattern.get("id"),
                "中文名": pattern.get("chinese_name", ""),
                "核心问题": pattern.get("core_question", ""),
                "命中关键词": ", ".join(pattern.get("matched_keywords", [])),
            }
        )
    show_table(pattern_rows)

    left, right = st.columns(2)
    with left:
        section("问题拆解")
        show_list(analyzer.get("problem_decomposition", []))
    with right:
        section("关键瓶颈")
        show_list(analyzer.get("key_bottlenecks", []))

    section("研究假设")
    hypothesis_rows = []
    for item in report.get("hypothesis_generator", []):
        if isinstance(item, dict):
            row = dict(item)
            row["inspired_by_pattern"] = pattern_label(row.get("inspired_by_pattern"))
            hypothesis_rows.append(row)
    show_table(hypothesis_rows, height=310)

    section("假设质量评分说明")
    st.caption("每条假设会被启发式评估 novelty、plausibility、testability、insightfulness，用于帮助筛选更值得推进的研究方向。")

    section("实验路线")
    show_table(report.get("experiment_planner", []), height=310)

    left, right = st.columns(2)
    with left:
        section("评价指标")
        evaluation = report.get("evaluation_planner", {})
        for key, value in evaluation.items():
            st.markdown(f"**{key}**")
            show_list(value if isinstance(value, list) else [value])
    with right:
        section("风险识别")
        st.json(report.get("risk_analyzer", {}))

    section("项目时间线")
    show_table(report.get("project_timeline", []))


def page_persona(problem: str):
    render_header(
        "科学家人格",
        "同一个研究问题可以切换不同科学家思维风格，观察假设和实验设计如何变化。",
    )
    labels = persona_options()
    label_to_mode = {label: mode for mode, label in labels}
    selected_label = st.selectbox("选择人格模式", [label for _, label in labels], index=0)
    mode = label_to_mode[selected_label]

    report = cached_persona(problem, mode)
    persona = report.get("selected_persona", {})

    col1, col2, col3 = st.columns(3)
    col1.metric("当前人格", persona.get("display_name", persona.get("id", "unknown")))
    col2.metric("模式 ID", persona.get("id", "unknown"))
    col3.metric("假设数量", len(report.get("persona_hypotheses", [])))

    section("思维风格")
    st.write(persona.get("thinking_style", "暂无"))
    if persona.get("question_bias"):
        section("该人格会优先追问")
        show_list(persona.get("question_bias", []))

    section("问题重述")
    st.info(report.get("persona_reframe", {}).get("reframed_problem", "暂无"))

    section("人格化假设")
    show_table(report.get("persona_hypotheses", []), height=300)

    section("人格化实验设计")
    show_table(report.get("persona_experiments", []), height=300)

    with st.expander("查看用于 LLM 的 Persona Prompt"):
        st.code(report.get("persona_llm_prompt", ""), language="text")


def page_compare(problem: str):
    render_header(
        "人格对比",
        "快速比较 Feynman、Goodenough、Doudna、Karikó、Curie、Einstein 六种思维风格。",
    )
    result = cached_compare(problem)
    show_table(result.get("comparison", []), height=360)
    section("如何解读对比结果")
    st.markdown(
        """
        - **Feynman** 更适合追问隐藏假设和极简模型。
        - **Goodenough** 更适合材料、器件、结构-性能-机制问题。
        - **Doudna** 更适合把自然机制改造成可编程工具。
        - **Karikó** 更适合长期失败、异常现象和平台瓶颈。
        - **Curie** 更适合长期观测和异常信号积累。
        - **Einstein** 更适合理论框架重构和概念矛盾。
        """
    )
    section("展示价值")
    st.write("这个页面适合组会演示：同一课题在不同科学家人格下，会得到不同的问题重构、第一假设和关键对照实验。")


def page_evaluation(problem: str):
    render_header(
        "评估结果",
        "展示四系统比较、综合功能评估、历史发现回放、假设生成、研究规划和鲁棒性测试。",
    )
    evals = cached_eval_files()
    comparison = evals["comparison"]
    comprehensive = evals["comprehensive"]
    layered = evals["layered"]
    robustness = evals["robustness"]

    section("四系统比较")
    show_table(flatten_scores(comparison.get("aggregate_scores", {})))

    section("评估层级说明")
    show_table(EVALUATION_NOTES, height=230)

    col1, col2, col3 = st.columns(3)
    col1.metric("综合通过率", f"{comprehensive.get('summary', {}).get('pass_rate', 0):.2f}")
    col2.metric("综合平均分", comprehensive.get("summary", {}).get("average_score", 0))
    robustness_summary = eval_summary(robustness)
    col3.metric("鲁棒性平均分", robustness_summary.get("average_score", 0))

    left, right = st.columns(2)
    with left:
        section("分层评估")
        show_table(layered_summary_rows(layered.get("summary", {})))
    with right:
        section("鲁棒性评估")
        st.json(robustness_summary)

    section("结果解读")
    st.markdown(
        """
        当前结果说明：加入科学家思维模板和人格路由后，输出更容易包含机制假设、对照实验、评价指标和风险识别。
        但这些分数仍来自项目内置评估集，正式暑研报告中应继续加入导师或研究生匿名评分。
        """
    )

    with st.expander("查看当前课题的实时路由结果"):
        st.json(cached_route(problem))


def page_academic_evolution(problem: str):
    render_header(
        "资料进化",
        "联网搜索学术元数据，先进入候选队列，人工确认后再加入本地 RAG 用户索引。",
    )

    config = load_config()
    pending = load_pending()
    accepted = load_accepted()
    status = embedding_index_status()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("候选资料", len(pending))
    c2.metric("用户索引", len(accepted))
    c3.metric("索引包含用户资料", "是" if status["includes_user_index"] else "否")
    c4.metric("索引状态", "最新" if status["index_exists"] and status["accepted_hash_matches"] else "需重建")

    section("API 配置")
    notice = st.session_state.pop("academic_evolution_notice", "")
    if notice:
        st.success(notice)

    with st.form("academic_config_form"):
        enabled = config.get("enabled_sources", {})
        col1, col2, col3, col4 = st.columns(4)
        openalex_enabled = col1.checkbox("OpenAlex", value=enabled.get("openalex", True))
        semantic_enabled = col2.checkbox("Semantic Scholar", value=enabled.get("semantic_scholar", False))
        crossref_enabled = col3.checkbox("Crossref", value=enabled.get("crossref", False))
        arxiv_enabled = col4.checkbox("arXiv", value=enabled.get("arxiv", False))

        email = st.text_input("邮箱 / User-Agent mailto", value=config.get("email", ""))
        semantic_key = st.text_input("Semantic Scholar API key（可选，本地保存）", value=config.get("semantic_scholar_api_key", ""), type="password")
        col1, col2, col3 = st.columns(3)
        max_results = col1.number_input("每个来源最多结果数", min_value=1, max_value=20, value=int(config.get("max_results_per_source") or 10))
        year_from = col2.text_input("起始年份", value=str(config.get("year_from") or ""))
        year_to = col3.text_input("结束年份", value=str(config.get("year_to") or ""))

        if st.form_submit_button("保存本地配置"):
            next_config = {
                **DEFAULT_CONFIG,
                "enabled_sources": {
                    "openalex": openalex_enabled,
                    "semantic_scholar": semantic_enabled,
                    "crossref": crossref_enabled,
                    "arxiv": arxiv_enabled,
                },
                "email": email,
                "semantic_scholar_api_key": semantic_key,
                "semantic_scholar_api_key_env": config.get("semantic_scholar_api_key_env", "SEMANTIC_SCHOLAR_API_KEY"),
                "max_results_per_source": int(max_results),
                "year_from": year_from.strip(),
                "year_to": year_to.strip(),
                "request_timeout_seconds": int(config.get("request_timeout_seconds") or 20),
            }
            save_local_config(next_config)
            st.success(f"已保存到本地配置：{CONFIG_LOCAL_PATH}")

    section("联网搜索")
    search_query = st.text_input("搜索 query", value=problem)
    if st.button("搜索并加入候选队列"):
        with st.spinner("正在搜索学术元数据..."):
            candidates, errors = search_academic_sources(search_query, config=load_config())
            pending_after = append_pending(candidates)
        st.success(f"新增候选 {len(candidates)} 条；当前候选队列 {len(pending_after)} 条。")
        if errors:
            st.warning("部分来源搜索失败。")
            st.json(errors)
        st.cache_data.clear()

    section("候选队列")
    pending = load_pending()
    if pending:
        rows = [
            {
                "id": item.get("id"),
                "来源": item.get("source_api"),
                "年份": item.get("year"),
                "标题": item.get("title"),
                "DOI": item.get("doi"),
                "质量分": item.get("quality_score"),
                "理由": item.get("score_reason"),
            }
            for item in pending
        ]
        show_table(rows, height=260)
        labels = {f"{item.get('title')} ({item.get('source_api')}, {item.get('year')})": item for item in pending}
        selected_label = st.selectbox("选择一个候选进行审核", list(labels))
        selected = labels[selected_label]
        st.json(selected)
        left, right = st.columns(2)
        if left.button("接受入库", key="accept_academic_candidate"):
            accept_candidate(selected["id"])
            st.info("接受资料只更新本地用户索引；如需让向量检索使用新资料，请在本页下方重建 embedding 索引。")
            st.success("已加入用户索引。请重建 embedding 索引以启用向量检索。")
            st.session_state["academic_evolution_notice"] = "资料已加入用户索引。请重建 embedding 索引，让新资料进入向量检索。"
            st.cache_data.clear()
            st.rerun()
        if right.button("拒绝 / 标记重复", key="reject_academic_candidate"):
            reject_candidate(selected["id"])
            st.info("已从候选队列移除。")
            st.cache_data.clear()
            st.rerun()
    else:
        st.info("暂无候选资料。")

    section("用户索引")
    accepted = load_accepted()
    accepted_rows = [
        {
            "来源": item.get("source_api"),
            "年份": item.get("year"),
            "标题": item.get("title"),
            "DOI": item.get("doi"),
            "作者": ", ".join(item.get("authors") or []),
            "URL": item.get("url"),
            "入库时间": item.get("accepted_at"),
        }
        for item in accepted
    ]
    show_table(accepted_rows, height=300)

    section("索引状态")
    st.json(status)
    if st.button("重建本地 embedding 索引（包含用户索引）"):
        with st.spinner("正在重建 CPU embedding 索引..."):
            meta = build_index(DEFAULT_CORPUS_PATH, DEFAULT_INDEX_PATH, DEFAULT_META_PATH, DEFAULT_MODEL_NAME, include_user_index=True)
        st.success("索引已重建。")
        st.json(meta)
        st.session_state["academic_evolution_notice"] = "embedding 索引已重建，accepted 用户资料现在会参与 RAG 检索。"
        st.cache_data.clear()
        st.rerun()


def page_database(problem: str):
    render_header(
        "数据库浏览",
        "浏览科学家人格库、思维模式库、深度案例库和物理诺奖资料索引。",
    )
    patterns = load_json(ROOT / "phase2_thinking_patterns" / "thinking_patterns.json", [])
    cases = load_json(ROOT / "phase1_scientist_thinking" / "scientist_cases.json", [])
    physics_index = load_json(ROOT / "phase1_scientist_thinking" / "physics_nobel_60_reading_index.json", [])
    personas = load_personas()

    section("科学家人格库")
    persona_rows = [{"id": key, **value} for key, value in personas.items()]
    show_table(persona_rows, height=250)

    section("思维模式库")
    pattern_rows = []
    for item in patterns:
        pattern_rows.append(
            {
                "id": item.get("id"),
                "name": item.get("display_name"),
                "中文名": item.get("chinese_name"),
                "best_for": ", ".join(item.get("best_for", [])),
                "source_scientists": ", ".join(item.get("source_scientists", [])),
            }
        )
    show_table(pattern_rows, height=320)

    left, right = st.columns(2)
    with left:
        section("深度案例库")
        case_rows = []
        if isinstance(cases, list):
            for item in cases:
                case_rows.append(
                    {
                        "scientist": item.get("scientist"),
                        "field": item.get("field"),
                        "thinking_pattern": item.get("thinking_pattern"),
                    }
                )
        show_table(case_rows, height=260)
    with right:
        section("物理诺奖资料索引")
        if isinstance(physics_index, list):
            show_table(physics_index[:60], height=260)
        else:
            st.json(physics_index)


def main():
    page, problem = sidebar()
    if page == "项目总览":
        page_overview(problem)
    elif page == "自动路由":
        page_router(problem)
    elif page == "RAG 证据":
        page_rag(problem)
    elif page == "研究方案":
        page_agent(problem)
    elif page == "科学家人格":
        page_persona(problem)
    elif page == "人格对比":
        page_compare(problem)
    elif page == "资料进化":
        page_academic_evolution(problem)
    elif page == "评估结果":
        page_evaluation(problem)
    elif page == "数据库浏览":
        page_database(problem)


if __name__ == "__main__":
    main()
