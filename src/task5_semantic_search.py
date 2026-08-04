"""
Task 5 — Semantic Search Module (Dense Retrieval).

Embed câu truy vấn bằng cùng `embed_text` đã dùng ở Task 4, sau đó
truy vấn vector store và trả về top-k chunks theo cosine similarity.
"""

from __future__ import annotations

from .task4_chunking_indexing import embed_text, get_collection


def semantic_search(query: str, top_k: int = 10) -> list[dict]:
    """Tìm kiếm ngữ nghĩa sử dụng vector similarity.

    Returns:
        List of {'content': str, 'score': float, 'metadata': dict}
        Sorted by score descending.
    """
    collection = get_collection()
    query_vector = embed_text(query)
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    output: list[dict] = []
    for doc, meta, dist in zip(documents, metadatas, distances):
        # ChromaDB cosine distance is on [0, 2]; we already clamped to [0, 1]
        # in the SQLite adapter. So similarity = 1 - dist.
        score = max(0.0, 1.0 - dist)
        output.append({
            "content": doc,
            "score": round(score, 4),
            "metadata": meta,
        })
    output.sort(key=lambda x: x["score"], reverse=True)
    return output[:top_k]


if __name__ == "__main__":
    results = semantic_search("Atomic Habits James Clear four laws of behaviour change", top_k=5)
    for r in results:
        print(f"[{r['score']:.3f}] {r['content'][:100]}...")