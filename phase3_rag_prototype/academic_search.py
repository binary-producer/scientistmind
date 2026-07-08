import argparse
import json
import os
import pathlib
import sys
import time
import xml.etree.ElementTree as ET

import requests

try:
    from academic_rank import ACCEPTED_PATH, PENDING_PATH, dedupe_candidates, read_jsonl, write_jsonl
except ImportError:
    from .academic_rank import ACCEPTED_PATH, PENDING_PATH, dedupe_candidates, read_jsonl, write_jsonl


BASE = pathlib.Path(__file__).resolve().parent
CONFIG_EXAMPLE_PATH = BASE / "academic_source_config.example.json"
CONFIG_LOCAL_PATH = BASE / "academic_source_config.local.json"

DEFAULT_CONFIG = {
    "enabled_sources": {
        "openalex": True,
        "semantic_scholar": False,
        "crossref": False,
        "arxiv": False,
    },
    "email": "",
    "semantic_scholar_api_key": "",
    "semantic_scholar_api_key_env": "SEMANTIC_SCHOLAR_API_KEY",
    "max_results_per_source": 10,
    "year_from": "",
    "year_to": "",
    "request_timeout_seconds": 20,
}


def load_config(path=CONFIG_LOCAL_PATH):
    if pathlib.Path(path).exists():
        with open(path, encoding="utf-8") as f:
            loaded = json.load(f)
        config = {**DEFAULT_CONFIG, **loaded}
        config["enabled_sources"] = {**DEFAULT_CONFIG["enabled_sources"], **loaded.get("enabled_sources", {})}
        return config
    return dict(DEFAULT_CONFIG)


def save_local_config(config, path=CONFIG_LOCAL_PATH):
    pathlib.Path(path).write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")


def write_example_config(path=CONFIG_EXAMPLE_PATH):
    if not pathlib.Path(path).exists():
        pathlib.Path(path).write_text(json.dumps(DEFAULT_CONFIG, ensure_ascii=False, indent=2), encoding="utf-8")


def headers_for(config):
    email = config.get("email") or "local-user@example.com"
    return {"User-Agent": f"ScientistMind-Agent/0.1 (mailto:{email})"}


def abstract_from_openalex(index):
    if not index:
        return ""
    terms = []
    for term, positions in index.items():
        for pos in positions:
            terms.append((pos, term))
    return " ".join(term for _pos, term in sorted(terms))


def search_openalex(query, config):
    params = {
        "search": query,
        "per-page": int(config.get("max_results_per_source") or 10),
        "sort": "cited_by_count:desc",
    }
    if config.get("email"):
        params["mailto"] = config["email"]
    filters = []
    if config.get("year_from"):
        filters.append(f"from_publication_date:{config['year_from']}-01-01")
    if config.get("year_to"):
        filters.append(f"to_publication_date:{config['year_to']}-12-31")
    if filters:
        params["filter"] = ",".join(filters)
    response = requests.get(
        "https://api.openalex.org/works",
        params=params,
        headers=headers_for(config),
        timeout=int(config.get("request_timeout_seconds") or 20),
    )
    response.raise_for_status()
    rows = []
    for item in response.json().get("results", []):
        source = (item.get("primary_location") or {}).get("source") or {}
        rows.append(
            {
                "source_api": "openalex",
                "title": item.get("display_name") or "",
                "abstract": abstract_from_openalex(item.get("abstract_inverted_index")),
                "doi": item.get("doi") or "",
                "year": item.get("publication_year"),
                "authors": [
                    ((authorship.get("author") or {}).get("display_name") or "")
                    for authorship in item.get("authorships", [])
                    if (authorship.get("author") or {}).get("display_name")
                ][:8],
                "venue": source.get("display_name") or "",
                "url": item.get("doi") or item.get("id") or "",
                "citation_count": item.get("cited_by_count"),
                "source_record_id": item.get("id") or "",
                "query": query,
                "keywords": query.split(),
            }
        )
    return rows


def search_semantic_scholar(query, config):
    api_key = os.environ.get(config.get("semantic_scholar_api_key_env", "")) or config.get("semantic_scholar_api_key")
    headers = headers_for(config)
    if api_key:
        headers["x-api-key"] = api_key
    params = {
        "query": query,
        "limit": int(config.get("max_results_per_source") or 10),
        "fields": "title,abstract,year,authors,venue,citationCount,url,externalIds",
    }
    response = requests.get(
        "https://api.semanticscholar.org/graph/v1/paper/search",
        params=params,
        headers=headers,
        timeout=int(config.get("request_timeout_seconds") or 20),
    )
    response.raise_for_status()
    rows = []
    for item in response.json().get("data", []):
        external_ids = item.get("externalIds") or {}
        rows.append(
            {
                "source_api": "semantic_scholar",
                "title": item.get("title") or "",
                "abstract": item.get("abstract") or "",
                "doi": external_ids.get("DOI") or "",
                "year": item.get("year"),
                "authors": [author.get("name", "") for author in item.get("authors", []) if author.get("name")][:8],
                "venue": item.get("venue") or "",
                "url": item.get("url") or "",
                "citation_count": item.get("citationCount"),
                "source_record_id": item.get("paperId") or "",
                "query": query,
                "keywords": query.split(),
            }
        )
    return rows


def search_crossref(query, config):
    params = {
        "query.bibliographic": query,
        "rows": int(config.get("max_results_per_source") or 10),
        "select": "DOI,title,abstract,published-print,published-online,author,container-title,URL,is-referenced-by-count",
    }
    if config.get("email"):
        params["mailto"] = config["email"]
    response = requests.get(
        "https://api.crossref.org/works",
        params=params,
        headers=headers_for(config),
        timeout=int(config.get("request_timeout_seconds") or 20),
    )
    response.raise_for_status()
    rows = []
    for item in response.json().get("message", {}).get("items", []):
        year = None
        for key in ["published-print", "published-online"]:
            parts = (item.get(key) or {}).get("date-parts") or []
            if parts and parts[0]:
                year = parts[0][0]
                break
        rows.append(
            {
                "source_api": "crossref",
                "title": (item.get("title") or [""])[0],
                "abstract": item.get("abstract") or "",
                "doi": item.get("DOI") or "",
                "year": year,
                "authors": [
                    " ".join([name for name in [author.get("given"), author.get("family")] if name])
                    for author in item.get("author", [])
                ][:8],
                "venue": (item.get("container-title") or [""])[0],
                "url": item.get("URL") or "",
                "citation_count": item.get("is-referenced-by-count"),
                "source_record_id": item.get("DOI") or "",
                "query": query,
                "keywords": query.split(),
            }
        )
    return rows


def search_arxiv(query, config):
    params = {
        "search_query": f"all:{query}",
        "start": 0,
        "max_results": int(config.get("max_results_per_source") or 10),
        "sortBy": "relevance",
    }
    time.sleep(3)
    response = requests.get(
        "https://export.arxiv.org/api/query",
        params=params,
        headers=headers_for(config),
        timeout=int(config.get("request_timeout_seconds") or 20),
    )
    response.raise_for_status()
    root = ET.fromstring(response.text)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    rows = []
    for entry in root.findall("atom:entry", ns):
        title = " ".join(entry.findtext("atom:title", default="", namespaces=ns).split())
        summary = " ".join(entry.findtext("atom:summary", default="", namespaces=ns).split())
        published = entry.findtext("atom:published", default="", namespaces=ns)
        authors = [node.findtext("atom:name", default="", namespaces=ns) for node in entry.findall("atom:author", ns)]
        rows.append(
            {
                "source_api": "arxiv",
                "title": title,
                "abstract": summary,
                "doi": "",
                "year": int(published[:4]) if published[:4].isdigit() else None,
                "authors": [author for author in authors if author][:8],
                "venue": "arXiv",
                "url": entry.findtext("atom:id", default="", namespaces=ns),
                "citation_count": None,
                "source_record_id": entry.findtext("atom:id", default="", namespaces=ns),
                "query": query,
                "keywords": query.split(),
            }
        )
    return rows


SEARCHERS = {
    "openalex": search_openalex,
    "semantic_scholar": search_semantic_scholar,
    "crossref": search_crossref,
    "arxiv": search_arxiv,
}


def search_academic_sources(query, config=None):
    config = config or load_config()
    rows = []
    errors = []
    enabled = config.get("enabled_sources", {})
    for source, searcher in SEARCHERS.items():
        if not enabled.get(source):
            continue
        try:
            rows.extend(searcher(query, config))
        except Exception as exc:
            errors.append({"source_api": source, "error": str(exc)})
    existing = read_jsonl(PENDING_PATH) + read_jsonl(ACCEPTED_PATH)
    candidates = dedupe_candidates(rows, existing_rows=existing)
    return candidates, errors


def append_pending(candidates):
    rows = read_jsonl(PENDING_PATH)
    merged = dedupe_candidates(rows + candidates)
    write_jsonl(PENDING_PATH, merged)
    return merged


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Search academic metadata sources and append pending RAG candidates.")
    parser.add_argument("query", nargs="+", help="Research topic or academic query")
    parser.add_argument("--config", default=str(CONFIG_LOCAL_PATH))
    parser.add_argument("--no-save", action="store_true")
    args = parser.parse_args()

    config = load_config(args.config)
    candidates, errors = search_academic_sources(" ".join(args.query), config=config)
    pending = append_pending(candidates) if not args.no_save else []
    print(
        json.dumps(
            {
                "candidate_count": len(candidates),
                "pending_count": len(pending) if not args.no_save else None,
                "errors": errors,
                "candidates": candidates,
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
