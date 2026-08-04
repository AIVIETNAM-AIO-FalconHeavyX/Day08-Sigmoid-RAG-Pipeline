"""
RAG Chatbot — Book Review & Summarization (Streamlit)

Kết nối RAG pipeline (Task 9 retrieval + Task 10 generation) với giao diện
chat thân thiện. Hỗ trợ:
- Suggested questions
- Chat memory (multi-turn)
- Display citation + source metadata
- Sidebar tuning: top_k, retrieval source filter

Run:
    streamlit run app.py

Trong môi trường không có `streamlit` (lab offline), vẫn chạy được
`python -X utf8 -m streamlit run app.py` nếu package đã cài.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Optional streamlit import — degrade gracefully when running tests.
try:
    import streamlit as st
    STREAMLIT_AVAILABLE = True
except ImportError:
    STREAMLIT_AVAILABLE = False

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))


# =============================================================================
# Streamlit-only UI
# =============================================================================

if STREAMLIT_AVAILABLE:
    st.set_page_config(
        page_title="📚 Book Review RAG Chatbot",
        page_icon="📚",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Sidebar --------------------------------------------------------------
    with st.sidebar:
        st.title("📚 Book Review RAG")
        st.caption("Trợ lý tóm tắt & review sách chuyên sâu")

        st.divider()
        st.subheader("💡 Câu hỏi gợi ý")
        suggestions = [
            "Trình bày 4 định luật thay đổi hành vi trong Atomic Habits?",
            "Carol Dweck định nghĩa growth mindset như thế nào?",
            "Deep work theo Cal Newport là gì?",
            "Bốn giai đoạn tư duy theo Thinking, Fast and Slow?",
            "7 thói quen của Stephen Covey gồm những gì?",
            "Data Mining với Python giới thiệu thuật toán nào?",
        ]
        for s in suggestions:
            if st.button(s, use_container_width=True, key=f"sug_{s[:18]}"):
                st.session_state["pending_query"] = s

        st.divider()
        st.subheader("⚙️ Thiết lập")
        top_k = st.slider("Số chunks retrieval (top_k)", 3, 10, 5)
        show_sources = st.checkbox("Hiển thị nguồn tham khảo", True)
        score_threshold = st.slider("Threshold fallback PageIndex", 0.0, 0.5, 0.05, 0.01)

        st.divider()
        st.caption("**Kiến trúc pipeline:**")
        st.caption(
            "Hybrid Retrieval (Hash-Trick Dense + BM25) → RRF Rerank → "
            "PageIndex Vectorless Fallback → Extractive Generation có Citation"
        )

    # Session state --------------------------------------------------------
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "pending_query" not in st.session_state:
        st.session_state.pending_query = None

    # Main chat ------------------------------------------------------------
    st.title("📚 Book Review RAG Chatbot")
    st.caption("Hệ thống hỏi đáp nội dung sách — Hybrid Retrieval + Generation có Citation")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant" and show_sources and msg.get("sources"):
                with st.expander(f"📚 Nguồn tham khảo ({len(msg['sources'])} chunks)"):
                    for i, src in enumerate(msg["sources"], 1):
                        meta = src.get("metadata", {})
                        source_name = meta.get("source", "Unknown")
                        doc_type = meta.get("type", "unknown")
                        score = src.get("score", 0)
                        st.markdown(
                            f"**[{i}] {source_name}** `{doc_type}` | score: `{score:.4f}`"
                        )
                        st.text(src.get("content", "")[:300] + "...")
                        st.divider()

    user_input = st.chat_input("Nhập câu hỏi về review/tóm tắt sách...")
    query = user_input or st.session_state.pending_query

    if query:
        st.session_state.pending_query = None
        st.session_state.messages.append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.markdown(query)

        with st.chat_message("assistant"):
            with st.spinner("Đang truy xuất và tổng hợp câu trả lời..."):
                try:
                    from src.task10_generation import generate_with_citation
                    response = generate_with_citation(query, top_k=top_k)
                    answer = response.get("answer", "Chưa thể trả lời.")
                    sources = response.get("sources", [])
                except Exception as exc:  # noqa: BLE001
                    answer = f"❌ **Lỗi khi chạy RAG Pipeline:** {exc}"
                    sources = []

            st.markdown(answer)

            if show_sources and sources:
                with st.expander(f"📚 Nguồn tham khảo ({len(sources)} chunks)"):
                    for i, src in enumerate(sources, 1):
                        meta = src.get("metadata", {})
                        source_name = meta.get("source", "Unknown")
                        doc_type = meta.get("type", "unknown")
                        score = src.get("score", 0)
                        st.markdown(
                            f"**[{i}] {source_name}** `{doc_type}` | score: `{score:.4f}`"
                        )
                        st.text(src.get("content", "")[:300] + "...")
                        st.divider()

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": sources,
        })
else:
    # When streamlit isn't installed, expose a CLI demo so the module
    # remains importable and runnable for verification.
    if __name__ == "__main__":
        print("streamlit is not installed in this environment.")
        print("Falling back to CLI demo of the RAG pipeline:")
        from src.task10_generation import generate_with_citation

        for q in [
            "Trình bày 4 định luật thay đổi hành vi trong Atomic Habits?",
            "Carol Dweck định nghĩa growth mindset như thế nào?",
        ]:
            result = generate_with_citation(q, top_k=3)
            print(f"\nQ: {q}")
            print(f"A: {result['answer'][:400]}")
            print(f"[Sources: {len(result['sources'])} | via {result['retrieval_source']}]")