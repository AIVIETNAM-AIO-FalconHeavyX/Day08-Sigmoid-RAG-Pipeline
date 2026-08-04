"""
Task 7 — Reranking Module.

Cung cấp 3 phương pháp rerank:
- RRF (Reciprocal Rank Fusion) — mặc định, k=60.
- Cross-encoder via Jina API (optional, cần JINA_API_KEY).
- MMR (Maximal Marginal Relevance) — diversity-aware reranking.

Cảnh báo RRF (xem README): điểm RRF chỉ phụ thuộc thứ hạng, top-1 luôn xấp
xỉ 1/(k+1) ≈ 0.0164. ĐỪNG dùng để quyết định fallback — giữ cosine gốc.
"""

from __future__ import annotations

import math
import os
from typing import Iterable


# =============================================================================
# CROSS-ENCODER (Jina API — optional)
# =============================================================================

def rerank_cross_encoder(
    query: str, candidates: list[dict], top_k: int = 5
) -> list[dict]:
    """Rerank via Jina Reranker API. Requires JINA_API_KEY env var."""
    api_key = os.getenv("JINA_API_KEY")
    if not api_key:
        # Graceful fallback: trả về danh sách theo score hiện tại.
        return sorted(candidates, key=lambda c: c.get("score", 0), reverse=True)[:top_k]
    try:
        import requests
        response = requests.post(
            "https://api.jina.ai/v1/rerank",
            headers={"Authorization": f"Bearer {api_key}"},
            json={
                "model": "jina-reranker-v2-base-multilingual",
                "query": query,
                "documents": [c["content"] for c in candidates],
                "top_n": top_k,
            },
            timeout=10,
        )
        response.raise_for_status()
        reranked = response.json().get("results", [])
        return [
            {**candidates[r["index"]], "score": r["relevance_score"]}
            for r in reranked
        ]
    except Exception:
        return sorted(candidates, key=lambda c: c.get("score", 0), reverse=True)[:top_k]


# =============================================================================
# MMR
# =============================================================================

def rerank_mmr(
    query_embedding: list[float],
    candidates: list[dict],
    top_k: int = 5,
    lambda_param: float = 0.7,
) -> list[dict]:
    """Maximal Marginal Relevance — chọn vừa relevant vừa diverse."""
    if not candidates:
        return []

    def _cos(a: list[float], b: list[float]) -> float:
        na = math.sqrt(sum(x * x for x in a)) or 1.0
        nb = math.sqrt(sum(x * x for x in b)) or 1.0
        return sum(x * y for x, y in zip(a, b)) / (na * nb)

    # Compute embeddings if missing.
    if "embedding" not in candidates[0]:
        from .task4_chunking_indexing import embed_text
        for c in candidates:
            c["embedding"] = embed_text(c["content"])

    selected: list[int] = []
    remaining = set(range(len(candidates)))

    while len(selected) < min(top_k, len(candidates)):
        best_idx = -1
        best_score = -math.inf
        for idx in remaining:
            relevance = _cos(query_embedding, candidates[idx]["embedding"])
            max_sim = 0.0
            for sel in selected:
                s = _cos(candidates[idx]["embedding"], candidates[sel]["embedding"])
                if s > max_sim:
                    max_sim = s
            mmr_score = lambda_param * relevance - (1 - lambda_param) * max_sim
            if mmr_score > best_score:
                best_score = mmr_score
                best_idx = idx
        if best_idx < 0:
            break
        selected.append(best_idx)
        remaining.discard(best_idx)

    return [{**candidates[i], "score": candidates[i].get("score", 0.0)} for i in selected]


# =============================================================================
# RRF (mặc định)
# =============================================================================

def rerank_rrf(
    ranked_lists: list[list[dict]], top_k: int = 5, k: int = 60
) -> list[dict]:
    """Reciprocal Rank Fusion.

    RRF(d) = Σ_r 1 / (k + rank_r(d))
    """
    rrf_scores: dict[str, float] = {}
    content_map: dict[str, dict] = {}

    for ranked_list in ranked_lists:
        for rank, item in enumerate(ranked_list, start=1):
            key = item["content"]
            rrf_scores[key] = rrf_scores.get(key, 0.0) + 1.0 / (k + rank)
            content_map[key] = item

    sorted_items = sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)
    results: list[dict] = []
    for content, score in sorted_items[:top_k]:
        item = content_map[content].copy()
        item["score"] = round(float(score), 6)
        results.append(item)
    return results


# =============================================================================
# Unified interface
# =============================================================================

def rerank(
    query: str,
    candidates: list[dict],
    top_k: int = 5,
    method: str = "rrf",
    ranked_lists: list[list[dict]] | None = None,
) -> list[dict]:
    """Unified reranking interface.

    Args:
        query: câu truy vấn
        candidates: danh sách candidates (cho cross-encoder)
        top_k: số kết quả
        method: "rrf" | "cross_encoder" | "mmr"
        ranked_lists: danh sách ranked lists (cho RRF)
    """
    if method == "cross_encoder":
        return rerank_cross_encoder(query, candidates, top_k)
    if method == "mmr":
        from .task4_chunking_indexing import embed_text
        query_embedding = embed_text(query)
        return rerank_mmr(query_embedding, candidates, top_k)
    if method == "rrf":
        if ranked_lists is None:
            return sorted(candidates, key=lambda c: c.get("score", 0), reverse=True)[:top_k]
        return rerank_rrf(ranked_lists, top_k)
    raise ValueError(f"Unknown rerank method: {method}")


if __name__ == "__main__":
    dummy = [
        {"content": "Atomic Habits - four laws of behaviour change", "score": 0.8, "metadata": {}},
        {"content": "Deep work - ability to focus", "score": 0.6, "metadata": {}},
        {"content": "Mindset - growth mindset is essential", "score": 0.5, "metadata": {}},
    ]
    out = rerank_rrf([dummy], top_k=2)
    for r in out:
        print(f"[{r['score']:.4f}] {r['content']}")