import hashlib
import json
import pathlib
import re
from datetime import datetime, timezone


BASE = pathlib.Path(__file__).resolve().parent
PENDING_PATH = BASE / "pending_academic_sources.jsonl"
ACCEPTED_PATH = BASE / "accepted_academic_sources.jsonl"


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def normalize_doi(value):
    if not value:
        return ""
    value = str(value).strip().lower()
    value = re.sub(r"^https?://(dx\.)?doi\.org/", "", value)
    value = value.replace("doi:", "").strip()
    return value


def normalize_title(value):
    text = re.sub(r"\s+", " ", str(value or "")).strip().lower()
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", text).strip()


def candidate_key(candidate):
    doi = normalize_doi(candidate.get("doi"))
    if doi:
        return f"doi::{doi}"
    return f"title::{normalize_title(candidate.get('title'))}::{candidate.get('year') or ''}"


def make_candidate_id(candidate):
    source = candidate.get("source_api", "unknown")
    key = candidate_key(candidate)
    digest = hashlib.sha1(f"{source}::{key}".encode("utf-8")).hexdigest()[:16]
    return f"{source}::{digest}"


def score_candidate(candidate):
    score = 0
    reasons = []
    if candidate.get("title"):
        score += 2
        reasons.append("has title")
    if candidate.get("abstract"):
        score += 3
        reasons.append("has abstract")
    if candidate.get("doi"):
        score += 2
        reasons.append("has DOI")
    if candidate.get("year"):
        score += 1
        reasons.append("has year")
    if candidate.get("url"):
        score += 1
        reasons.append("has source URL")
    if candidate.get("citation_count"):
        score += 1
        reasons.append("has citation signal")
    return min(score, 10), ", ".join(reasons) or "minimal metadata"


def normalize_candidate(raw):
    title = re.sub(r"\s+", " ", str(raw.get("title") or "")).strip()
    if not title:
        return None
    candidate = {
        "id": raw.get("id"),
        "source_api": raw.get("source_api", "unknown"),
        "title": title,
        "abstract": re.sub(r"\s+", " ", str(raw.get("abstract") or "")).strip(),
        "doi": normalize_doi(raw.get("doi")),
        "year": raw.get("year"),
        "authors": raw.get("authors") or [],
        "venue": raw.get("venue") or "",
        "url": raw.get("url") or "",
        "citation_count": raw.get("citation_count"),
        "query": raw.get("query") or "",
        "keywords": raw.get("keywords") or [],
        "source_record_id": raw.get("source_record_id") or "",
        "created_at": raw.get("created_at") or utc_now(),
    }
    candidate["id"] = candidate["id"] or make_candidate_id(candidate)
    candidate["dedupe_key"] = candidate_key(candidate)
    candidate["quality_score"], candidate["score_reason"] = score_candidate(candidate)
    return candidate


def read_jsonl(path):
    path = pathlib.Path(path)
    if not path.exists():
        return []
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def write_jsonl(path, rows):
    path = pathlib.Path(path)
    text = "\n".join(json.dumps(row, ensure_ascii=False) for row in rows)
    path.write_text(text + ("\n" if text else ""), encoding="utf-8")


def dedupe_candidates(candidates, existing_rows=None):
    existing_keys = {candidate_key(row) for row in existing_rows or []}
    seen = set(existing_keys)
    result = []
    for raw in candidates:
        candidate = normalize_candidate(raw)
        if not candidate:
            continue
        key = candidate["dedupe_key"]
        if key in seen:
            continue
        seen.add(key)
        result.append(candidate)
    return sorted(result, key=lambda item: item.get("quality_score", 0), reverse=True)


def accepted_to_rag_doc(candidate):
    authors = candidate.get("authors") or []
    parts = [
        f"Academic source: {candidate.get('title', '')}",
        f"Source API: {candidate.get('source_api', '')}",
        f"Year: {candidate.get('year', '')}",
        f"Venue: {candidate.get('venue', '')}",
        f"DOI: {candidate.get('doi', '')}",
        "Authors: " + "; ".join(authors),
        "Keywords: " + "; ".join(candidate.get("keywords") or []),
        f"Abstract: {candidate.get('abstract', '')}",
    ]
    return {
        "id": f"academic::{candidate['id']}",
        "title": candidate["title"],
        "doc_type": "academic_source",
        "text": "\n".join(parts).strip(),
        "metadata": {
            "source_api": candidate.get("source_api", ""),
            "doi": candidate.get("doi", ""),
            "year": candidate.get("year"),
            "authors": authors,
            "venue": candidate.get("venue", ""),
            "url": candidate.get("url", ""),
            "accepted_at": candidate.get("accepted_at", ""),
            "query": candidate.get("query", ""),
            "sources": [candidate.get("url", "")] if candidate.get("url") else [],
        },
    }


def load_accepted_docs(path=ACCEPTED_PATH):
    return [accepted_to_rag_doc(row) for row in read_jsonl(path)]
