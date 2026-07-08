import argparse
import hashlib
import json
import pathlib
import sys
import warnings

from simple_retriever import load_corpus
from academic_rank import ACCEPTED_PATH


BASE = pathlib.Path(__file__).resolve().parent
DEFAULT_MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
DEFAULT_CORPUS_PATH = BASE / "rag_corpus.jsonl"
DEFAULT_INDEX_PATH = BASE / "embedding_index.npz"
DEFAULT_META_PATH = BASE / "embedding_index_meta.json"


class VectorIndexError(RuntimeError):
    pass


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_optional(path):
    path = pathlib.Path(path)
    if not path.exists():
        return ""
    return sha256_file(path)


def build_embedding_text(doc):
    metadata = json.dumps(doc.get("metadata", {}), ensure_ascii=False, sort_keys=True)
    return "\n".join(
        [
            f"Title: {doc['title']}",
            f"Type: {doc['doc_type']}",
            f"Metadata: {metadata}",
            doc["text"],
        ]
    )


def load_text_embedding(model_name):
    try:
        from fastembed import TextEmbedding
    except ImportError as exc:
        raise VectorIndexError(
            "fastembed is not installed. Run setup_env.ps1 or install streamlit_app/requirements.txt."
        ) from exc

    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message=".*now uses mean pooling.*")
        try:
            return TextEmbedding(model_name=model_name, providers=["CPUExecutionProvider"])
        except TypeError:
            return TextEmbedding(model_name=model_name)


def normalize_vector(vector):
    import numpy as np

    norm = np.linalg.norm(vector)
    if norm == 0:
        return vector
    return vector / norm


def load_index(index_path=None, meta_path=None, corpus_path=None):
    import numpy as np

    index_path = pathlib.Path(index_path) if index_path else DEFAULT_INDEX_PATH
    meta_path = pathlib.Path(meta_path) if meta_path else DEFAULT_META_PATH
    corpus_path = pathlib.Path(corpus_path) if corpus_path else DEFAULT_CORPUS_PATH

    if not index_path.exists() or not meta_path.exists():
        raise VectorIndexError(
            "Embedding index not found. Build it with: python phase3_rag_prototype/build_embedding_index.py"
        )

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    include_user_index = bool(meta.get("include_user_index"))
    docs = load_corpus(corpus_path, include_user_index=include_user_index)
    current_hash = sha256_file(corpus_path)
    current_user_hash = sha256_optional(ACCEPTED_PATH)
    doc_ids = [doc["id"] for doc in docs]

    user_hash_matches = (not include_user_index) or meta.get("accepted_user_index_sha256") == current_user_hash
    if meta.get("corpus_sha256") != current_hash or not user_hash_matches or meta.get("document_ids") != doc_ids:
        raise VectorIndexError(
            "Embedding index is stale. Rebuild it with: python phase3_rag_prototype/build_embedding_index.py"
        )

    embeddings = np.load(index_path)["embeddings"]
    if len(embeddings) != len(docs):
        raise VectorIndexError("Embedding index document count does not match rag_corpus.jsonl.")

    return docs, embeddings, meta


def search(query, top_k=6, index_path=None, meta_path=None, corpus_path=None, model_name=None):
    import numpy as np

    docs, embeddings, meta = load_index(index_path=index_path, meta_path=meta_path, corpus_path=corpus_path)
    model_name = model_name or meta.get("model_name") or DEFAULT_MODEL_NAME
    model = load_text_embedding(model_name)
    query_embedding = np.array(next(model.query_embed(query)), dtype="float32")
    query_embedding = normalize_vector(query_embedding)

    scores = embeddings @ query_embedding
    ranked = np.argsort(scores)[::-1][:top_k]
    results = []
    for idx in ranked:
        doc = docs[int(idx)]
        score = float(scores[int(idx)])
        results.append(
            {
                "score": round(score, 4),
                "vector_score": round(score, 4),
                "id": doc["id"],
                "title": doc["title"],
                "doc_type": doc["doc_type"],
                "matched_terms": [],
                "retrieval_sources": ["vector"],
                "text": doc["text"],
                "metadata": doc["metadata"],
            }
        )
    return results


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Search the ScientistMind embedding index.")
    parser.add_argument("query", nargs="+", help="Research question or keywords")
    parser.add_argument("--top-k", type=int, default=6)
    args = parser.parse_args()

    results = search(" ".join(args.query), top_k=args.top_k)
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
