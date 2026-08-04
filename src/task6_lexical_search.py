"""
Task 6 — Lexical Search Module (BM25).

Mặc định sử dụng BM25. Nếu dùng phương pháp khác (TF-IDF, Elasticsearch,
Weaviate BM25 built-in), hãy giải thích cơ chế trong buổi demo → +5 bonus.

Cài đặt:
    pip install rank-bm25

BM25 hoạt động thế nào:
    - Term Frequency (TF): từ xuất hiện nhiều trong document → điểm cao
    - Inverse Document Frequency (IDF): từ hiếm → quan trọng hơn
    - Document length normalization: document dài không bị ưu tiên quá mức
    - Formula: score(q,d) = Σ IDF(qi) * (tf(qi,d) * (k1+1)) / (tf(qi,d) + k1*(1-b+b*|d|/avgdl))
    - k1=1.5 (term saturation), b=0.75 (length normalization)
"""

from pathlib import Path
import re

import numpy as np
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

STANDARDIZED_DIR = Path(__file__).parent.parent / "data" / "standardized"

CORPUS: list[dict] = []
_BM25: BM25Okapi | None = None


def _tokenize(text: str) -> list[str]:
    """Tokenize text for BM25 while preserving words, numbers, and Vietnamese text."""
    return re.findall(r"\w+", text.lower(), flags=re.UNICODE)


def _load_corpus() -> list[dict]:
    """Load Markdown documents from data/standardized/ as the lexical corpus."""
    corpus = []
    for path in sorted(STANDARDIZED_DIR.rglob("*.md")):
        content = path.read_text(encoding="utf-8").strip()
        if not content:
            continue
        corpus.append({
            "content": content,
            "metadata": {
                "source": str(path.relative_to(STANDARDIZED_DIR)),
                "path": str(path),
                "type": path.parent.name,
            },
        })
    return corpus


def build_bm25_index(corpus: list[dict]):
    """
    Xây dựng BM25 index từ corpus.

    Args:
        corpus: List of {'content': str, 'metadata': dict}
    """
    tokenized_corpus = [_tokenize(doc["content"]) for doc in corpus]
    return BM25Okapi(tokenized_corpus)


def _ensure_index() -> tuple[list[dict], BM25Okapi | None]:
    global CORPUS, _BM25
    if not CORPUS:
        CORPUS = _load_corpus()
    if CORPUS and _BM25 is None:
        _BM25 = build_bm25_index(CORPUS)
    return CORPUS, _BM25


def _fallback_tfidf_scores(query: str, corpus: list[dict]) -> np.ndarray:
    """Fallback for out-of-vocabulary queries so lexical_search still ranks docs."""
    texts = [doc["content"] for doc in corpus]
    vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), lowercase=True)
    matrix = vectorizer.fit_transform(texts + [query])
    return cosine_similarity(matrix[-1], matrix[:-1]).ravel()


def lexical_search(query: str, top_k: int = 10) -> list[dict]:
    """
    Tìm kiếm từ khóa sử dụng BM25.

    Args:
        query: Câu truy vấn
        top_k: Số lượng kết quả tối đa

    Returns:
        List of {
            'content': str,
            'score': float,      # BM25 score
            'metadata': dict
        }
        Sorted by score descending.
    """
    corpus, bm25 = _ensure_index()
    if not corpus or bm25 is None or top_k <= 0:
        return []

    tokenized_query = _tokenize(query)
    scores = bm25.get_scores(tokenized_query) if tokenized_query else np.zeros(len(corpus))

    if float(np.max(scores)) <= 0:
        scores = _fallback_tfidf_scores(query, corpus)

    top_indices = np.argsort(scores)[::-1][:top_k]
    results = []
    for idx in top_indices:
        score = float(scores[idx])
        if score <= 0:
            continue
        results.append({
            "content": corpus[idx]["content"],
            "score": score,
            "metadata": corpus[idx]["metadata"],
        })
    return results


if __name__ == "__main__":
    # Test
    results = lexical_search("phương thức thanh toán shopee", top_k=5)
    for r in results:
        print(f"[{r['score']:.3f}] {r['content'][:100]}...")
