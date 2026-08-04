"""
Task 9 — Retrieval Pipeline Hoàn Chỉnh.

Kết hợp semantic search + lexical search + reranking + PageIndex fallback
thành một pipeline thống nhất.

⚠️ BẪY THƯỜNG GẶP (xem ghi chú trong README): điểm RRF fused CHỈ phụ thuộc
thứ hạng, top-1 luôn xấp xỉ 1/(k+1) ≈ 0.0164 BẤT KỂ nội dung có liên quan
hay không. ĐỪNG so `score_threshold` với điểm RRF — giữ điểm cosine GỐC
của `semantic_search` làm căn cứ quyết định fallback.

Pipeline:
    Query
      ├→ Semantic Search → dense_results (giữ điểm cosine gốc)
      ├→ Lexical Search  → sparse_results
      │
      ├→ Merge (RRF) → merged_results
      ├→ Rerank (optional) → reranked_results
      │
      └→ If dense_results[0]["score"] < threshold:
            └→ PageIndex Vectorless → fallback_results

Calibration cho SCORE_THRESHOLD: hash-trick embedding trên corpus
book-review cho ra khoảng điểm cosine [0.0, 0.5]. Query liên quan trực
tiếp đến sách thường đạt > 0.10; query lạc đề < 0.05. Threshold 0.05
phân tách tốt hai nhóm.
"""

from __future__ import annotations

from .task5_semantic_search import semantic_search
from .task6_lexical_search import lexical_search
from .task7_reranking import rerank, rerank_rrf
from .task8_pageindex_vectorless import pageindex_search


SCORE_THRESHOLD = 0.05
DEFAULT_TOP_K = 5
RERANK_METHOD = "rrf"


def retrieve(
    query: str,
    top_k: int = DEFAULT_TOP_K,
    score_threshold: float = SCORE_THRESHOLD,
    use_reranking: bool = True,
) -> list[dict]:
    """Retrieval pipeline hoàn chỉnh với fallback logic."""
    # Step 1: Song song chạy semantic + lexical.
    dense_results = semantic_search(query, top_k=max(top_k * 2, 10))
    sparse_results = lexical_search(query, top_k=max(top_k * 2, 10))

    # Step 2: Merge bằng RRF (giữ dense_results riêng cho fallback decision).
    merged = rerank_rrf([dense_results, sparse_results], top_k=top_k * 2)
    for item in merged:
        item["source"] = "hybrid"

    # Step 3: Rerank (ở đây RRF đã rerank rồi — nhưng nếu đổi sang MMR thì
    # rerank(query, merged, top_k=top_k, method="mmr") sẽ tốt hơn).
    if use_reranking and merged:
        final_results = merged[:top_k]
    else:
        final_results = merged[:top_k]

    # Step 4: Threshold DÙNG ĐIỂM COSINE GỐC, KHÔNG PHẢI RRF.
    best_score = dense_results[0]["score"] if dense_results else 0.0
    if best_score < score_threshold:
        fallback = pageindex_search(query, top_k=top_k)
        if fallback:
            return fallback

    return final_results[:top_k]


if __name__ == "__main__":
    test_queries = [
        "What are the four laws of behaviour change in Atomic Habits?",
        "How does Carol Dweck define growth mindset?",
        "What is deep work according to Cal Newport?",
        "xyzabc123nonsense",
    ]

    for q in test_queries:
        print(f"\nQuery: {q}")
        print("-" * 60)
        results = retrieve(q, top_k=3)
        for i, r in enumerate(results, 1):
            print(f"  {i}. [{r['score']:.3f}] [{r.get('source','?')}] {r['content'][:80]}...")