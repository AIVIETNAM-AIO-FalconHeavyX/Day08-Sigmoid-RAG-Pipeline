# Bài Tập Nhóm — Book Review RAG Chatbot (Topic 7)

## Mục Tiêu

Nhóm tự đảm nhận **toàn bộ 6 role** để hoàn thành pipeline RAG end-to-end với dữ liệu sách thật (Topic 7: Trợ lý Review & Tóm tắt Sách Chuyên Sâu).

---

## Sản Phẩm Chính

### 1. RAG Chatbot (`app.py`)
- **UI**: Streamlit với chat memory + sidebar cấu hình.
- **Pipeline**: Hybrid Retrieval (Hash-Trick Dense 1024-dim + BM25) → RRF Rerank → PageIndex Vectorless Fallback → Extractive Generation có Citation.
- **Citation**: mỗi khẳng định kèm `[<Tên sách>, 2026]`.

### 2. RAG Evaluation Pipeline (`group_project/evaluation/`)
- 17 cặp Q&A trong `golden_dataset.json`.
- 2 config A/B:
  - **A**: hybrid (semantic + BM25 + RRF + PageIndex fallback)
  - **B**: dense-only (no RRF, no fallback)
- 6 metric: Hit@5, MRR, Context Recall (retrieval) + Faithfulness/Answer Relevance proxies (generation).
- Tích hợp RAGAS (chạy khi `ragas` package có sẵn).

---

## Kiến Trúc Hệ Thống

```
[Query]
    │
    ▼
┌──────────────────────────┐
│ Task 5: Semantic Search  │  ← embedding = hash-trick 1024-dim (stdib-only)
│ (cosine similarity)      │
└────────────┬─────────────┘
             │
             ▼
┌──────────────────────────┐
│ Task 6: BM25 Search      │  ← pure-Python BM25 (k1=1.5, b=0.75)
│ (lexical matching)       │
└────────────┬─────────────┘
             │
             ▼
┌──────────────────────────┐
│ Task 7: RRF Rerank       │  ← RRF(d) = Σ 1/(60 + rank_r(d))
└────────────┬─────────────┘
             │
             ▼
┌────────────────────────────────────────────┐
│ Task 9: Pipeline (fallback if cosine<0.05) │
│  ├→ hybrid results                          │
│  └→ if best cosine < 0.05 → PageIndex       │
└────────────┬───────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────┐
│ Task 10: Generation                        │
│  1. reorder_for_llm (lost in the middle)    │
│  2. format_context (source labels)          │
│  3. _call_llm (OpenRouter) hoặc            │
│     _extractive_answer (offline fallback)   │
└────────────┬───────────────────────────────┘
             │
             ▼
        [Answer + Citations]
```

---

## Phân Công Công Việc

| Role | Thành viên | Nhiệm vụ chính |
|---|---|---|
| Role 1 (Team Lead & RAG Architect) | Solo | Tổng hợp pipeline, supervisor, kiến trúc |
| Role 2 (Data & Pipeline Specialist) | Solo | Task 1 (thu thập sách), Task 3 (convert markdown), Task 4 (chunking + indexing) |
| Role 3 (Frontend & Chatbot Dev) | Solo | Task 2 (news snapshots), `app.py` (Streamlit UI), Task 10 (generation) |
| Role 4 (Retrieval & Search) | Solo | Task 5 (semantic search), Task 6 (BM25), Task 7 (RRF rerank) |
| Role 5 (Vectorless Fallback) | Solo | Task 8 (PageIndex vectorless proxy) |
| Role 6 (Evaluation & QA) | Solo | golden_dataset.json (17 Q&A), eval_pipeline.py, results.md |

---

## Hướng Dẫn Chạy

```bash
# 1) Chạy toàn bộ pipeline (Task 1 → 10)
python -m src.task1_collect_legal_docs   # books từ local PDFs
python -m src.task2_crawl_news           # snapshot metadata JSON
python -m src.task3_convert_markdown     # PDF/JSON → .md trong data/standardized/
python -m src.task4_chunking_indexing    # chunk + embed + index vào chroma_db/chroma.sqlite
python -m src.task9_retrieval_pipeline   # test retrieval + fallback

# 2) Chạy evaluation
python -m group_project.evaluation.eval_pipeline

# 3) Chạy Streamlit UI
streamlit run app.py
```

---

## Lưu Ý Kỹ Thuật

- **Môi trường offline (không pip)**: toàn bộ implementation dùng **stdlib-only** — hash-trick embedding thay cho `sentence-transformers`, SQLite thay cho ChromaDB, pure-Python BM25 thay cho `rank-bm25`, vectorless proxy (heading-based keyword matching) thay cho PageIndex SDK.
- **Môi trường production (có pip)**: thay `EMBEDDING_MODEL` sang `BAAI/bge-m3`, đổi `VECTOR_STORE` sang `chromadb`, dùng `rank-bm25` cho lexical search. Các interface `semantic_search`, `lexical_search`, `pageindex_search` giữ nguyên → drop-in replacement.
- **Cảnh báo RRF (xem README)**: điểm RRF fused chỉ phụ thuộc thứ hạng (top-1 ≈ 1/61 ≈ 0.016). Đừng so `score_threshold` với điểm RRF — pipeline dùng **cosine gốc** của `semantic_search` làm căn cứ quyết định fallback.