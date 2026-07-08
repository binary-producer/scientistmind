import argparse
import hashlib
import json
import pathlib
import sys
import warnings

from simple_retriever import load_corpus
from vector_retriever import DEFAULT_MODEL_NAME, build_embedding_text
from academic_rank import ACCEPTED_PATH


BASE = pathlib.Path(__file__).resolve().parent
DEFAULT_CORPUS_PATH = BASE / "rag_corpus.jsonl"
DEFAULT_INDEX_PATH = BASE / "embedding_index.npz"
DEFAULT_META_PATH = BASE / "embedding_index_meta.json"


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


def load_text_embedding(model_name):
    try:
        from fastembed import TextEmbedding
    except ImportError as exc:
        raise SystemExit(
            "fastembed is not installed. Run:\n"
            "  python -m pip install -r streamlit_app/requirements.txt"
        ) from exc

    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message=".*now uses mean pooling.*")
        try:
            return TextEmbedding(model_name=model_name, providers=["CPUExecutionProvider"])
        except TypeError:
            return TextEmbedding(model_name=model_name)


def normalize_rows(matrix):
    import numpy as np

    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return matrix / norms


def build_index(corpus_path, index_path, meta_path, model_name, include_user_index=False):
    import numpy as np

    corpus_path = pathlib.Path(corpus_path)
    index_path = pathlib.Path(index_path)
    meta_path = pathlib.Path(meta_path)

    docs = load_corpus(corpus_path, include_user_index=include_user_index)
    texts = [build_embedding_text(doc) for doc in docs]
    model = load_text_embedding(model_name)
    embeddings = np.array(list(model.embed(texts)), dtype="float32")
    embeddings = normalize_rows(embeddings).astype("float32")

    np.savez_compressed(index_path, embeddings=embeddings)
    meta = {
        "model_name": model_name,
        "corpus_path": str(corpus_path),
        "corpus_sha256": sha256_file(corpus_path),
        "include_user_index": include_user_index,
        "accepted_user_index_path": str(ACCEPTED_PATH),
        "accepted_user_index_sha256": sha256_optional(ACCEPTED_PATH),
        "document_count": len(docs),
        "document_ids": [doc["id"] for doc in docs],
        "embedding_dim": int(embeddings.shape[1]) if embeddings.size else 0,
    }
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return meta


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Build the local CPU embedding index for ScientistMind RAG.")
    parser.add_argument("--corpus", default=str(DEFAULT_CORPUS_PATH), help="Path to rag_corpus.jsonl")
    parser.add_argument("--index", default=str(DEFAULT_INDEX_PATH), help="Output .npz index path")
    parser.add_argument("--meta", default=str(DEFAULT_META_PATH), help="Output metadata JSON path")
    parser.add_argument("--model", default=DEFAULT_MODEL_NAME, help="FastEmbed model name")
    parser.add_argument("--include-user-index", action="store_true", help="Include accepted academic sources")
    args = parser.parse_args()

    meta = build_index(args.corpus, args.index, args.meta, args.model, include_user_index=args.include_user_index)
    print(json.dumps(meta, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
