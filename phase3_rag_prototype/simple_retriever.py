import json
import math
import pathlib
import re
import sys
from collections import Counter, defaultdict

try:
    from academic_rank import load_accepted_docs
except ImportError:
    from .academic_rank import load_accepted_docs


BASE = pathlib.Path(__file__).resolve().parent
TOKEN_RE = re.compile(r"[A-Za-z0-9_\-]+|[\u4e00-\u9fff]")
STOP_TOKENS = {"的", "了", "在", "是", "和", "与", "或", "及", "如", "何", "么"}

QUERY_EXPANSIONS = {
    "artemisinin": ["malaria", "herbal", "extract", "active", "compound", "tu"],
    "malaria": ["artemisinin", "parasite", "herbal", "drug", "screening"],
    "penicillin": ["fleming", "mold", "bacteria", "inhibition", "contamination"],
    "mold": ["penicillin", "bacteria", "inhibition", "fleming"],
    "insulin": ["sanger", "protein", "sequence", "amino", "acid", "chain"],
    "sequence": ["fragment", "protein", "chain", "ordering", "sanger"],
    "diffraction": ["x-ray", "crystal", "structure", "hodgkin"],
    "crystal": ["x-ray", "diffraction", "structure", "molecule"],
    "radium": ["curie", "radioactivity", "trace", "isolation", "polonium"],
    "radioactivity": ["curie", "radium", "polonium", "trace", "signal"],
    "transposon": ["mcclintock", "gene", "chromosome", "mobile", "element"],
    "phenotype": ["pattern", "inheritance", "chromosome", "gene", "mcclintock"],
    "higgs": ["particle", "mass", "mechanism", "prediction", "cern"],
    "battery": ["cathode", "anode", "electrode", "lithium", "ion", "energy", "density"],
    "cathode": ["battery", "electrode", "redox", "lithium", "structure"],
    "perovskite": ["solar", "photovoltaic", "stability", "degradation", "material", "interface"],
    "semiconductor": ["device", "defect", "recombination", "interface", "material", "photovoltaic"],
    "defect": ["recombination", "interface", "passivation", "semiconductor", "device"],
    "recombination": ["defect", "carrier", "lifetime", "semiconductor", "passivation"],
    "solar": ["photovoltaic", "perovskite", "stability", "semiconductor"],
    "lifetime": ["stability", "degradation", "failure", "long-term"],
    "degradation": ["failure", "stability", "lifetime", "interface", "defect"],
    "rna": ["mrna", "nucleoside", "inflammation", "protein", "delivery"],
    "mrna": ["rna", "nucleoside", "modification", "inflammation", "protein"],
    "crispr": ["cas9", "guide", "rna", "gene", "editing", "programmable"],
    "protein": ["enzyme", "biological", "mechanism", "design"],
    "catalyst": ["catalysis", "active", "site", "selectivity", "material", "structure"],
    "catalysis": ["catalyst", "active", "site", "selectivity", "reaction", "mechanism"],
    "co2": ["catalyst", "catalysis", "selectivity", "active", "site", "reaction"],
    "selectivity": ["catalyst", "catalysis", "active", "site", "reaction"],
    "detector": ["measurement", "instrument", "sensitivity", "signal", "calibration"],
    "measurement": ["detector", "instrument", "precision", "resolution", "calibration"],
    "gravitational": ["ligo", "waves", "detector", "signal", "measurement"],
    "quantum": ["entanglement", "measurement", "theory", "experiment"],
    "anomaly": ["unexpected", "signal", "phenomenon", "artefact"],
    "model": ["theory", "assumption", "prediction", "mechanism"],
    "theory": ["model", "prediction", "assumption", "validation"],
}

CHINESE_EXPANSIONS = {
    "青蒿素": ["malaria", "artemisinin", "herbal", "drug", "tu"],
    "疟疾": ["artemisinin", "parasite", "drug", "screening"],
    "青蒿": ["artemisinin", "herbal", "active", "compound"],
    "青霉素": ["penicillin", "fleming", "mold", "bacteria", "inhibition"],
    "霉菌": ["penicillin", "bacteria", "inhibition"],
    "胰岛素": ["insulin", "sanger", "protein", "sequence", "chain"],
    "蛋白序列": ["protein", "sequence", "fragment", "sanger"],
    "衍射": ["diffraction", "x-ray", "crystal", "structure"],
    "晶体": ["crystal", "x-ray", "diffraction", "structure"],
    "镭": ["radium", "curie", "radioactivity", "trace"],
    "放射性": ["radioactivity", "curie", "radium", "signal"],
    "转座子": ["transposon", "mcclintock", "chromosome", "gene"],
    "表型": ["phenotype", "inheritance", "chromosome", "pattern"],
    "电池": ["正极", "负极", "电极", "锂", "能量密度", "材料"],
    "正极": ["电池", "电极", "氧化还原", "锂", "结构"],
    "钙钛矿": ["太阳能", "光伏", "稳定性", "降解", "材料", "界面"],
    "寿命": ["稳定性", "降解", "失效", "长期"],
    "降解": ["失效", "稳定性", "寿命", "界面", "缺陷"],
    "蛋白": ["酶", "生物", "机制", "设计"],
    "基因": ["crispr", "cas9", "rna", "编辑"],
    "催化剂": ["catalyst", "catalysis", "active", "site", "selectivity", "材料", "结构"],
    "催化": ["catalyst", "catalysis", "active", "site", "selectivity", "机制"],
    "选择性": ["selectivity", "catalyst", "catalysis", "active", "site"],
    "还原": ["reduction", "reaction", "mechanism", "catalyst"],
    "探测器": ["测量", "仪器", "灵敏度", "信号", "校准"],
    "测量": ["探测器", "仪器", "精度", "分辨率", "校准"],
    "异常": ["意外", "信号", "现象", "假象"],
    "模型": ["理论", "假设", "预测", "机制"],
}

DOC_TYPE_BOOSTS = {
    "deep_scientist_case": 1.35,
    "academic_source": 1.2,
    "thinking_pattern": 1.15,
    "physics_nobel_index": 1.0,
}


def tokenize(text):
    return [tok.lower() for tok in TOKEN_RE.findall(text) if tok.lower() not in STOP_TOKENS]


def expand_query(query):
    tokens = tokenize(query)
    expanded = list(tokens)
    lowered_query = query.lower()
    for token in tokens:
        expanded.extend(QUERY_EXPANSIONS.get(token, []))
    for phrase, additions in CHINESE_EXPANSIONS.items():
        if phrase in query:
            expanded.extend(additions)
    if "solar cell" in lowered_query or "solar cells" in lowered_query:
        expanded.extend(["photovoltaic", "perovskite", "semiconductor", "stability"])
    if "gene editing" in lowered_query:
        expanded.extend(["crispr", "cas9", "guide", "rna", "programmable"])
    return [tok.lower() for tok in expanded]


def load_corpus(path=None, include_user_index=True):
    path = pathlib.Path(path) if path else BASE / "rag_corpus.jsonl"
    docs = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                docs.append(json.loads(line))
    if include_user_index:
        docs.extend(load_accepted_docs())
    return docs


class SimpleBM25Retriever:
    def __init__(self, docs):
        self.docs = docs
        self.doc_tokens = [self._doc_tokens(doc) for doc in docs]
        self.doc_lengths = [len(tokens) for tokens in self.doc_tokens]
        self.avgdl = sum(self.doc_lengths) / max(len(self.doc_lengths), 1)
        self.df = defaultdict(int)
        for tokens in self.doc_tokens:
            for tok in set(tokens):
                self.df[tok] += 1

    def _doc_tokens(self, doc):
        metadata_text = " ".join(str(value) for value in doc.get("metadata", {}).values())
        title_tokens = tokenize(doc["title"])
        body_tokens = tokenize(doc["text"])
        metadata_tokens = tokenize(metadata_text)
        return title_tokens * 3 + metadata_tokens * 2 + body_tokens

    def search(self, query, top_k=6):
        query_tokens = expand_query(query)
        if not query_tokens:
            return []
        query_counts = Counter(query_tokens)
        scores = []
        n = len(self.docs)
        k1 = 1.5
        b = 0.75
        for idx, tokens in enumerate(self.doc_tokens):
            tf = Counter(tokens)
            score = 0.0
            dl = self.doc_lengths[idx] or 1
            for tok, qf in query_counts.items():
                if tok not in tf:
                    continue
                df = self.df.get(tok, 0)
                idf = math.log(1 + (n - df + 0.5) / (df + 0.5))
                denom = tf[tok] + k1 * (1 - b + b * dl / self.avgdl)
                score += idf * (tf[tok] * (k1 + 1) / denom) * qf
            if score > 0:
                score *= DOC_TYPE_BOOSTS.get(self.docs[idx]["doc_type"], 1.0)
                scores.append((score, self.docs[idx]))
        scores.sort(key=lambda item: item[0], reverse=True)
        return [
            {
                "score": round(score, 4),
                "id": doc["id"],
                "title": doc["title"],
                "doc_type": doc["doc_type"],
                "matched_terms": sorted(set(query_tokens) & set(tokenize(doc["title"] + "\n" + doc["text"])))[:20],
                "text": doc["text"],
                "metadata": doc["metadata"],
            }
            for score, doc in scores[:top_k]
        ]


def search(query, top_k=6, include_user_index=True):
    return SimpleBM25Retriever(load_corpus(include_user_index=include_user_index)).search(query, top_k=top_k)


def main():
    import argparse

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Search the ScientistMind local RAG corpus.")
    parser.add_argument("query", nargs="+", help="Research question or keywords")
    parser.add_argument("--top-k", type=int, default=6)
    parser.add_argument("--no-user-index", action="store_true", help="Search only the built-in corpus")
    args = parser.parse_args()

    results = search(" ".join(args.query), top_k=args.top_k, include_user_index=not args.no_user_index)
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
