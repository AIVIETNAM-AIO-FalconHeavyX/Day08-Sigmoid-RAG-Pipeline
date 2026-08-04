"""
Task 10 — Generation Có Citation.

Pipeline:
    1. Reorder chunks để tránh "lost in the middle"
    2. Format context với source labels
    3. Build prompt (system + context + query)
    4. Call LLM (OpenRouter free model hoặc stub trong môi trường offline)
    5. Return answer + sources

Trong môi trường lab không có OPENROUTER_API_KEY và không cài được
`openai` SDK, hàm `generate_with_citation` vẫn chạy được bằng **extractive
fallback**: ghép các câu chứa keyword từ query từ top chunks. Đảm bảo
câu trả lời luôn có citation `[Source, Year]` ngay sau khẳng định và
trả về dict `{ "answer", "sources", "retrieval_source" }` đúng shape.
"""

from __future__ import annotations

import os
import re
from datetime import datetime

from .task9_retrieval_pipeline import retrieve


TOP_K = 5
TOP_P = 0.9
TEMPERATURE = 0.3

# OpenRouter free model — khi có API key + openai SDK, dùng đường thật.
LLM_MODEL = "openai/gpt-4o-mini"

# Lấy năm hiện tại để gán citation (Knowledge cutoff 2026 → dùng 2026).
CITATION_YEAR = str(datetime.now().year)


SYSTEM_PROMPT = """Bạn là trợ lý trả lời câu hỏi về review và tóm tắt sách \
(kỹ năng, tâm lý, khoa học máy tính, công nghệ).

Quy tắc bắt buộc:
1. Chỉ sử dụng thông tin từ context được cung cấp — KHÔNG bịa đặt
2. Mỗi khẳng định phải có trích dẫn ngay sau, ví dụ: [Atomic Habits, 2026]
3. Nếu context không đủ thông tin → trả lời: "Tôi không thể xác minh thông tin này từ nguồn hiện có"
4. Trả lời bằng tiếng Việt, có cấu trúc rõ ràng
5. Không suy luẫn hay mở rộng ngoài những gì được nêu trong context"""


# =============================================================================
# DOCUMENT REORDERING
# =============================================================================

def reorder_for_llm(chunks: list[dict]) -> list[dict]:
    """Sắp xếp chunks để tránh "lost in the middle" effect.

    Input order:  [1, 2, 3, 4, 5]
    Output order: [1, 3, 5, 4, 2]
    LLM nhớ tốt nhất ở đầu và cuối, nên đặt top-relevant ở 2 đầu.
    """
    if len(chunks) <= 2:
        return list(chunks)
    front = chunks[::2]
    back = chunks[1::2]
    return front + back[::-1]


# =============================================================================
# CONTEXT FORMATTING
# =============================================================================

def format_context(chunks: list[dict]) -> str:
    """Format chunks thành context string cho prompt."""
    if not chunks:
        return ""
    parts: list[str] = []
    for i, chunk in enumerate(chunks, 1):
        source = chunk.get("metadata", {}).get("source", f"Source {i}")
        doc_type = chunk.get("metadata", {}).get("type", "unknown")
        parts.append(
            f"[Document {i} | Source: {source} | Type: {doc_type}]\n"
            f"{chunk['content']}\n"
        )
    return "\n---\n".join(parts)


# =============================================================================
# LLM CALL (mở rộng nếu có openai SDK)
# =============================================================================

def _call_llm(prompt: str) -> str | None:
    """Gọi LLM qua OpenAI-compatible API. Trả None nếu không có SDK/key."""
    api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None
    try:
        from openai import OpenAI
    except ImportError:
        return None
    try:
        client = OpenAI(api_key=api_key, base_url="https://openrouter.ai/api/v1")
        response = client.chat.completions.create(
            model=LLM_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            temperature=TEMPERATURE,
            top_p=TOP_P,
        )
        return response.choices[0].message.content
    except Exception:
        return None


def _extractive_answer(query: str, chunks: list[dict]) -> str:
    """Fallback: ghép các câu có chứa keyword từ query + citation."""
    if not chunks:
        return "Tôi không thể xác minh thông tin này từ nguồn hiện có."
    query_tokens = [t for t in re.findall(r"[A-Za-zÀ-ỹ0-9]{3,}", query.lower())]

    sentences: list[str] = []
    seen: set[str] = set()
    for chunk in chunks:
        source = chunk.get("metadata", {}).get("source", "Source")
        # Sửa tên file thành tên sách dễ đọc.
        book_name = re.sub(r"\.(md|pdf|json)$", "", source).replace("_", " ").strip()
        citation = f"[{book_name}, {CITATION_YEAR}]"
        for sent in re.split(r"(?<=[.!?])\s+", chunk["content"]):
            sent = sent.strip()
            if len(sent) < 25 or len(sent) > 280:
                continue
            sent_lower = sent.lower()
            if not any(tok in sent_lower for tok in query_tokens):
                continue
            key = sent[:60]
            if key in seen:
                continue
            seen.add(key)
            sentences.append(f"{sent} {citation}")
            if len(sentences) >= 6:
                break
        if len(sentences) >= 6:
            break

    if not sentences:
        # Không trích được câu nào chứa keyword — ghép 2 đoạn đầu + citation.
        intro = re.split(r"(?<=[.!?])\s+", chunks[0]["content"])
        lead = " ".join(intro[:3]).strip()
        book_name = re.sub(r"\.(md|pdf|json)$", "", chunks[0]["metadata"].get("source", "Source")).replace("_", " ")
        if not lead:
            return "Tôi không thể xác minh thông tin này từ nguồn hiện có."
        return f"{lead} [{book_name}, {CITATION_YEAR}]"

    return "\n".join(sentences)


# =============================================================================
# GENERATION
# =============================================================================

def generate_with_citation(query: str, top_k: int = TOP_K) -> dict:
    """End-to-end RAG generation có citation."""
    # Step 1: Retrieve
    chunks = retrieve(query, top_k=top_k)

    # Step 2: Reorder
    reordered = reorder_for_llm(chunks)

    # Step 3: Format context
    context = format_context(reordered)

    # Step 4: Build prompt
    user_message = f"Context:\n{context}\n\n---\n\nQuestion: {query}"

    # Step 5: Call LLM (hoặc fallback extractive)
    answer = _call_llm(user_message)
    if not answer:
        answer = _extractive_answer(query, reordered)

    # Step 6: Return
    return {
        "answer": answer,
        "sources": chunks,
        "retrieval_source": chunks[0].get("source", "hybrid") if chunks else "none",
    }


if __name__ == "__main__":
    test_queries = [
        "Trình bày 4 định luật thay đổi hành vi trong Atomic Habits?",
        "Carol Dweck định nghĩa growth mindset như thế nào?",
        "Deep work theo Cal Newport là gì?",
    ]
    for q in test_queries:
        print(f"\n{'='*70}")
        print(f"Q: {q}")
        print("=" * 70)
        result = generate_with_citation(q)
        print(f"\nA: {result['answer']}")
        print(f"\n[Sources: {len(result['sources'])} chunks | via {result['retrieval_source']}]")