"""
Task 6 — Lexical Search Module (BM25).

Pure-Python implementation (không cần rank-bm25). BM25 dùng các tham số
chuẩn k1=1.5, b=0.75 theo Robertson & Zaragoza (2009).

Cách hoạt động:
- Term Frequency (TF): từ xuất hiện nhiều → điểm cao (với saturation).
- Inverse Document Frequency (IDF): từ hiếm → quan trọng hơn.
- Document length normalization: document dài không bị ưu tiên quá mức.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from .task4_chunking_indexing import load_documents, chunk_documents

CORPUS: list[dict] = []
_BM25_STATE: dict | None = None


# =============================================================================
# TOKENIZER
# =============================================================================

_TOKEN_RE = re.compile(r"[A-Za-zÀ-ỹ0-9]+")


def _tokenize(text: str) -> list[str]:
    """Lowercase + tách thành các token alphanumeric (covers Vietnamese + English)."""
    return [tok.lower() for tok in _TOKEN_RE.findall(text)]


# =============================================================================
# BM25 CORE
# =============================================================================

class _BM25:
    """Pure-Python BM25 (Okapi)."""

    def __init__(self, corpus_tokens: list[list[str]], k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b
        self.docs = corpus_tokens
        self.doc_lens = [len(d) for d in corpus_tokens]
        self.avgdl = sum(self.doc_lens) / max(1, len(self.doc_lens))
        self.doc_freqs: dict[str, int] = {}
        self.df: list[dict[str, int]] = []
        for tokens in corpus_tokens:
            tf: dict[str, int] = {}
            for tok in tokens:
                tf[tok] = tf.get(tok, 0) + 1
            self.df.append(tf)
            for tok in tf:
                self.doc_freqs[tok] = self.doc_freqs.get(tok, 0) + 1
        self.n_docs = len(corpus_tokens)
        # IDF — Robertson/Sparck Jones formulation với +1 để ổn định.
        self.idf: dict[str, float] = {
            tok: math.log((self.n_docs - df + 0.5) / (df + 0.5) + 1)
            for tok, df in self.doc_freqs.items()
        }

    def get_scores(self, query_tokens: list[str]) -> list[float]:
        scores = [0.0] * self.n_docs
        for q in query_tokens:
            if q not in self.idf:
                continue
            idf = self.idf[q]
            for idx, tf_dict in enumerate(self.df):
                f = tf_dict.get(q, 0)
                if f == 0:
                    continue
                dl = self.doc_lens[idx]
                denom = f + self.k1 * (1 - self.b + self.b * dl / max(1.0, self.avgdl))
                scores[idx] += idf * (f * (self.k1 + 1)) / denom
        return scores


def _build_corpus_and_index() -> tuple[list[dict], _BM25]:
    docs = load_documents()
    chunks = chunk_documents(docs)
    corpus_tokens = [_tokenize(c["content"]) for c in chunks]
    return chunks, _BM25(corpus_tokens)


def build_bm25_index(corpus: list[dict]) -> _BM25:
    """Public API — rebuild BM25 from an explicit corpus."""
    corpus_tokens = [_tokenize(c["content"]) for c in corpus]
    return _BM25(corpus_tokens)


def _ensure_index() -> tuple[list[dict], _BM25]:
    """Lazily build the global BM25 index from the vector store corpus."""
    global _BM25_STATE
    if _BM25_STATE is None:
        corpus, bm25 = _build_corpus_and_index()
        _BM25_STATE = {"corpus": corpus, "bm25": bm25}
        return corpus, bm25
    return _BM25_STATE["corpus"], _BM25_STATE["bm25"]


def lexical_search(query: str, top_k: int = 10) -> list[dict]:
    """Tìm kiếm từ khóa sử dụng BM25.

    Returns:
        List of {'content': str, 'score': float, 'metadata': dict}
        Sorted by BM25 score descending.
    """
    corpus, bm25 = _ensure_index()
    query_tokens = _tokenize(query)
    if not query_tokens:
        return []
    scores = bm25.get_scores(query_tokens)
    # Sort by score desc, keep top_k positive scores.
    ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)
    results: list[dict] = []
    for idx, score in ranked[:top_k]:
        if score <= 0:
            break
        results.append({
            "content": corpus[idx]["content"],
            "score": round(float(score), 4),
            "metadata": corpus[idx]["metadata"],
        })
    return results


if __name__ == "__main__":
    results = lexical_search("Atomic Habits James Clear four laws", top_k=5)
    for r in results:
        print(f"[{r['score']:.3f}] {r['content'][:100]}...")