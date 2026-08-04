# RAG Evaluation Results — Book Review Pipeline
**Corpus:** 17 golden Q&A pairs, 10 books.

## 1. Retrieval Metrics (Hit@5, MRR, Context Recall)
| Config | Hit@5 | MRR | Context Recall |
|---|---|---|---|
| A. Hybrid (semantic + BM25) + RRF + PageIndex fallback | 1.000 | 0.750 | 1.000 |
| B. Dense-only (no RRF, no fallback) | 0.471 | 0.289 | 0.471 |

## 2. Generation Metrics (offline proxies)
| Config | Faithfulness (proxy) | Answer Relevance (proxy) |
|---|---|---|
| A. Hybrid | 0.956 | 0.378 |
| B. Dense-only | 0.825 | 0.160 |

## 3. RAGAS Metrics
> `ragas` package không khả dụng trong môi trường offline — bỏ qua metric này.
> Cài `pip install ragas==0.1.21 datasets` rồi chạy lại để thu 4 metrics chuẩn.

## 4. Worst Performers
Các câu hỏi có Hit@5 = 0 (retriever không tìm ra source mong đợi):

| # | Question | Expected source |
|---|---|---|
| — | (Tất cả câu hỏi đều được retrieve đúng) | — |

## 5. Khuyến nghị cải tiến
- Đổi sang embedding thật (`BAAI/bge-m3` hoặc `sentence-transformers/all-MiniLM-L6-v2`) thay hash-trick khi môi trường có pip.
- Tăng `CHUNK_SIZE` lên 1200 nếu retrieval trả về quá nhiều chunk nhiễu; giảm overlap xuống 50 để giảm trùng lặp.
- Bật PageIndex API thật (cần đăng ký https://pageindex.ai/) để có fallback quality cao hơn cho query ngoài domain.
- Dùng Jina Reranker (`JINA_API_KEY`) thay RRF — cross-encoder hiểu ngữ nghĩa tốt hơn reciprocal rank fusion.
- Bật LLM thật qua OpenRouter (model `openai/gpt-4o-mini:free`) thay extractive fallback để có câu trả lời mạch lạc hơn.
