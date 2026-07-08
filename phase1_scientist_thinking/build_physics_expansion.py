import json
import pathlib
import re


BASE = pathlib.Path(__file__).resolve().parent


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def extract_slug(laureate_id):
    detail_path = BASE / "laureate_details" / f"laureate_{laureate_id}.json"
    if not detail_path.exists():
        return ""
    obj = load_json(detail_path)[0]
    for prize in obj.get("nobelPrizes", []):
        if prize.get("category", {}).get("en") != "Physics":
            continue
        for link in prize.get("links", []):
            if "laureate facts" not in link.get("class", []):
                continue
            match = re.search(r"/physics/(\d{4})/([^/]+)/facts/", link.get("href", ""))
            if match:
                return match.group(2)
    return ""


def broad_pattern(motivation):
    text = motivation.lower()
    if any(k in text for k in ["discovery", "observation", "detection"]):
        return "phenomenon-driven discovery"
    if any(k in text for k in ["invention", "method", "technique", "detector"]):
        return "instrument-method invention"
    if any(k in text for k in ["theory", "theoretical", "model", "prediction"]):
        return "theory-model construction"
    if any(k in text for k in ["experiments", "experimental"]):
        return "experimental validation"
    return "research reasoning case"


def template_for(pattern):
    templates = {
        "phenomenon-driven discovery": [
            "observe anomaly or new phenomenon",
            "rule out measurement artefacts",
            "connect signal to physical mechanism",
            "test against competing explanations",
            "generalize into a research question",
        ],
        "instrument-method invention": [
            "identify measurement or capability bottleneck",
            "design new apparatus or method",
            "calibrate against known standards",
            "use the method to access previously hidden regimes",
            "turn method into reusable platform",
        ],
        "theory-model construction": [
            "formalize unresolved conceptual problem",
            "introduce simplifying principle or symmetry",
            "derive testable consequence",
            "compare with existing experiments",
            "revise model under constraints",
        ],
        "experimental validation": [
            "translate theory into measurable prediction",
            "design decisive experiment",
            "control systematic errors",
            "compare observations with alternatives",
            "extract broader implication",
        ],
        "research reasoning case": [
            "define research puzzle",
            "identify key variable",
            "construct hypothesis",
            "seek validating evidence",
            "abstract reusable reasoning pattern",
        ],
    }
    return templates[pattern]


def main():
    api = load_json(BASE / "nobel_physics_api_recent.json")
    rows = []
    for prize in api["nobelPrizes"]:
        for laureate in prize.get("laureates", []):
            if len(rows) >= 60:
                break
            year = prize["awardYear"]
            laureate_id = laureate["id"]
            name = laureate.get("knownName", {}).get("en", "")
            motivation = laureate.get("motivation", {}).get("en", "")
            slug = extract_slug(laureate_id)
            root = f"https://www.nobelprize.org/prizes/physics/{year}/{slug}" if slug else ""
            pattern = broad_pattern(motivation)
            rows.append(
                {
                    "id": laureate_id,
                    "year": year,
                    "name": name,
                    "field": "Physics",
                    "official_motivation": motivation,
                    "broad_thinking_pattern": pattern,
                    "agent_template_seed": template_for(pattern),
                    "official_resources": {
                        "facts": f"{root}/facts/" if root else f"https://www.nobelprize.org/laureate/{laureate_id}",
                        "lecture_or_article": f"{root}/lecture/" if root else "",
                        "biographical_or_memoir": f"{root}/biographical/" if root else "",
                        "interview": f"{root}/interview/" if root else "",
                        "prize_summary": f"https://www.nobelprize.org/prizes/physics/{year}/summary/",
                    },
                    "phase1_extraction_questions": [
                        "What problem did this laureate make tractable?",
                        "What prior assumption or technical barrier had to be overcome?",
                        "What was the key turning point in the discovery path?",
                        "What hypothesis or physical model guided the work?",
                        "What experiment, observation, or proof made the result convincing?",
                    ],
                    "reading_status": "official metadata indexed; use linked lecture, biographical page, and interview for detailed manual extraction",
                }
            )
        if len(rows) >= 60:
            break

    (BASE / "physics_nobel_60_reading_index.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    lines = [
        "# 60 位物理诺贝尔奖得主扩展阅读索引",
        "",
        "本文件用于扩展 ScientistMind-Agent 第一阶段案例库。每个条目都指向诺奖官网的官方资料：lecture/article、biographical/memoir、interview。",
        "",
        "> 说明：本索引不保存全文，只保存官方来源链接、研究动机和初步思维模式标签。后续做 RAG 时可以按链接抓取或手动摘录。",
        "",
        "| 年份 | 得主 | 初步思维模式 | 官方动机 | 资料链接 |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        res = row["official_resources"]
        links = (
            f"[Facts]({res['facts']}) / "
            f"[Lecture]({res['lecture_or_article']}) / "
            f"[Bio]({res['biographical_or_memoir']}) / "
            f"[Interview]({res['interview']})"
        )
        motivation = row["official_motivation"].replace("|", "/")
        lines.append(
            f"| {row['year']} | {row['name']} | {row['broad_thinking_pattern']} | {motivation} | {links} |"
        )
    (BASE / "physics_nobel_60_reading_index.md").write_text("\n".join(lines), encoding="utf-8")

    tsv = []
    for row in rows:
        for kind, url in row["official_resources"].items():
            if kind == "prize_summary":
                continue
            tsv.append(f"{row['id']}\t{row['year']}\t{row['name']}\t{kind}\t{url}")
    (BASE / "physics_60_candidate_resource_urls.tsv").write_text("\n".join(tsv), encoding="utf-8")

    print(f"Generated {len(rows)} physics laureate entries.")


if __name__ == "__main__":
    main()
