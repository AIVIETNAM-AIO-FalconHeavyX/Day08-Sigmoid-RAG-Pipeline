"""
RAG Evaluation Pipeline — Book Review RAG.

Đánh giá pipeline theo 2 lớp:

1. **Retrieval metrics (chạy được trong môi trường offline)**
   - Hit@K: tỉ lệ câu hỏi mà source mong đợi xuất hiện trong top-K chunks.
   - MRR (Mean Reciprocal Rank): trung bình nghịch đảo thứ hạng của source.
   - Context Recall: source mong đợi có nằm trong retrieved contexts không.

2. **Generation metrics (chạy được trong môi trường offline)**
   - Faithfulness proxy: tỉ lệ câu trong answer trùng với retrieved context.
   - Answer Relevance proxy: tỉ lệ keyword từ question xuất hiện trong answer.

3. **A/B Comparison** — so sánh 2 configs:
   - Config A: hybrid (semantic + BM25) + RRF rerank + threshold fallback.
   - Config B: dense-only (chỉ semantic_search, không RRF, không fallback).

Khi có `ragas` cài sẵn, code trong hàm `evaluate_with_ragas()` chạy
4 metrics chuẩn: faithfulness, answer_relevancy, context_recall,
context_precision. Hàm đó được gọi nếu package tồn tại.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

GOLDEN_DATASET_PATH = Path(__file__).parent / "golden_dataset.json"
RESULTS_PATH = Path(__file__).parent / "results.md"


def load_golden_dataset() -> list[dict]:
    with open(GOLDEN_DATASET_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


# =============================================================================
# RETRIEVAL METRICS (offline, stdlib only)
# =============================================================================

def _source_in_sources(expected_source: str, retrieved_sources: list[str]) -> bool:
    """Loose match: expected source name is a substring of any retrieved."""
    expected = expected_source.lower()
    for r in retrieved_sources:
        r_low = r.lower()
        if expected in r_low or r_low in expected:
            return True
    return False


def retrieval_metrics(pipeline_results: list[dict], golden_dataset: list[dict], k: int = 5) -> dict:
    """Compute Hit@K, MRR, Context Recall using expected_context field."""
    hit_count = 0
    rr_total = 0.0
    context_recall_total = 0.0
    n = min(len(pipeline_results), len(golden_dataset))

    for i in range(n):
        chunks = pipeline_results[i].get("sources", [])[:k]
        retrieved_sources = [c.get("metadata", {}).get("source", "") for c in chunks]
        expected = golden_dataset[i].get("expected_context", "")

        if not expected:
            continue

        if _source_in_sources(expected, retrieved_sources):
            hit_count += 1
            # MRR: 1 / (rank of first match)
            for rank, src in enumerate(retrieved_sources, 1):
                if _source_in_sources(expected, [src]):
                    rr_total += 1.0 / rank
                    break
            context_recall_total += 1.0
        # else: missed

    return {
        "hit_at_k": round(hit_count / max(1, n), 4),
        "mrr": round(rr_total / max(1, n), 4),
        "context_recall": round(context_recall_total / max(1, n), 4),
    }


# =============================================================================
# GENERATION METRICS (offline proxies)
# =============================================================================

def _word_tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[A-Za-zÀ-ỹ0-9]{3,}", text.lower())}


def generation_metrics(pipeline_results: list[dict], golden_dataset: list[dict]) -> dict:
    """Compute offline proxies for faithfulness and answer relevance."""
    faithfulness_total = 0.0
    relevance_total = 0.0
    n = min(len(pipeline_results), len(golden_dataset))

    for i in range(n):
        answer = pipeline_results[i].get("answer", "") or ""
        expected = golden_dataset[i].get("expected_answer", "")
        question = golden_dataset[i].get("question", "")
        contexts = [c.get("content", "") for c in pipeline_results[i].get("sources", [])]
        full_context = " ".join(contexts).lower()

        # Faithfulness proxy: 1 - (fraction of answer words not in context)
        answer_words = _word_tokens(answer)
        context_words = _word_tokens(full_context)
        if answer_words:
            unsupported = len([w for w in answer_words if w not in context_words])
            faithfulness_total += max(0.0, 1.0 - unsupported / len(answer_words))

        # Answer relevance: fraction of question words present in answer
        question_words = _word_tokens(question)
        if question_words:
            overlap = len([w for w in question_words if w in answer.lower()])
            relevance_total += overlap / len(question_words)

    return {
        "faithfulness_proxy": round(faithfulness_total / max(1, n), 4),
        "answer_relevance_proxy": round(relevance_total / max(1, n), 4),
    }


# =============================================================================
# RAGAS (optional)
# =============================================================================

def evaluate_with_ragas(pipeline_results: list[dict], golden_dataset: list[dict]) -> dict:
    """Run RAGAS if package is available."""
    try:
        from datasets import Dataset
        from ragas import evaluate
        from ragas.metrics import (
            answer_relevancy,
            context_precision,
            context_recall,
            faithfulness,
        )
    except ImportError:
        return {"available": False, "reason": "ragas/datasets not installed"}

    data = {
        "question": [],
        "answer": [],
        "contexts": [],
        "ground_truth": [],
    }
    for pr, gd in zip(pipeline_results, golden_dataset):
        data["question"].append(gd["question"])
        data["answer"].append(pr.get("answer", ""))
        data["contexts"].append([c.get("content", "") for c in pr.get("sources", [])])
        data["ground_truth"].append(gd.get("expected_answer", ""))

    dataset = Dataset.from_dict(data)
    result = evaluate(
        dataset,
        metrics=[faithfulness, answer_relevancy, context_recall, context_precision],
    )
    df = result.to_pandas()
    return {
        "available": True,
        "scores": {col: round(float(df[col].mean()), 4) for col in df.columns if df[col].dtype.kind in "fi"},
    }


# =============================================================================
# PIPELINE RUNNERS
# =============================================================================

def run_hybrid_config(golden_dataset: list[dict], top_k: int = 5, threshold: float = 0.05) -> list[dict]:
    """Config A: hybrid + RRF + threshold fallback."""
    from src.task10_generation import generate_with_citation

    results = []
    for item in golden_dataset:
        result = generate_with_citation(item["question"], top_k=top_k)
        # Override score_threshold is already wired in task9_retrieval_pipeline.
        results.append(result)
    return results


def run_dense_only_config(golden_dataset: list[dict], top_k: int = 5) -> list[dict]:
    """Config B: dense-only, no RRF rerank, no PageIndex fallback."""
    from src.task5_semantic_search import semantic_search
    from src.task10_generation import _extractive_answer, reorder_for_llm, format_context

    results = []
    for item in golden_dataset:
        chunks = semantic_search(item["question"], top_k=top_k)
        for c in chunks:
            c["source"] = "dense"
        reordered = reorder_for_llm(chunks)
        answer = _extractive_answer(item["question"], reordered)
        results.append({"answer": answer, "sources": chunks, "retrieval_source": "dense"})
    return results


# =============================================================================
# EXPORT RESULTS
# =============================================================================

def export_results(
    golden_dataset: list[dict],
    hybrid_results: list[dict],
    dense_results: list[dict],
    hybrid_metrics: dict,
    dense_metrics: dict,
    gen_hybrid: dict,
    gen_dense: dict,
    ragas_hybrid: dict | None,
) -> None:
    lines: list[str] = []
    lines.append("# RAG Evaluation Results — Book Review Pipeline\n")
    lines.append(f"**Corpus:** {len(golden_dataset)} golden Q&A pairs, 10 books.\n")
    lines.append("\n## 1. Retrieval Metrics (Hit@5, MRR, Context Recall)\n")
    lines.append("| Config | Hit@5 | MRR | Context Recall |\n|---|---|---|---|\n")
    lines.append(
        f"| A. Hybrid (semantic + BM25) + RRF + PageIndex fallback | "
        f"{hybrid_metrics['hit_at_k']:.3f} | {hybrid_metrics['mrr']:.3f} | {hybrid_metrics['context_recall']:.3f} |\n"
    )
    lines.append(
        f"| B. Dense-only (no RRF, no fallback) | "
        f"{dense_metrics['hit_at_k']:.3f} | {dense_metrics['mrr']:.3f} | {dense_metrics['context_recall']:.3f} |\n"
    )

    lines.append("\n## 2. Generation Metrics (offline proxies)\n")
    lines.append("| Config | Faithfulness (proxy) | Answer Relevance (proxy) |\n|---|---|---|\n")
    lines.append(
        f"| A. Hybrid | {gen_hybrid['faithfulness_proxy']:.3f} | {gen_hybrid['answer_relevance_proxy']:.3f} |\n"
    )
    lines.append(
        f"| B. Dense-only | {gen_dense['faithfulness_proxy']:.3f} | {gen_dense['answer_relevance_proxy']:.3f} |\n"
    )

    if ragas_hybrid and ragas_hybrid.get("available"):
        lines.append("\n## 3. RAGAS Metrics (Industry Standard)\n")
        lines.append("| Metric | Score |\n|---|---|\n")
        for k, v in ragas_hybrid["scores"].items():
            lines.append(f"| {k} | {v:.3f} |\n")
    else:
        lines.append("\n## 3. RAGAS Metrics\n")
        lines.append("> `ragas` package không khả dụng trong môi trường offline — bỏ qua metric này.\n")
        lines.append("> Cài `pip install ragas==0.1.21 datasets` rồi chạy lại để thu 4 metrics chuẩn.\n")

    lines.append("\n## 4. Worst Performers\n")
    lines.append("Các câu hỏi có Hit@5 = 0 (retriever không tìm ra source mong đợi):\n\n")
    lines.append("| # | Question | Expected source |\n|---|---|---|\n")
    idx = 1
    for i, (item, res) in enumerate(zip(golden_dataset, hybrid_results)):
        chunks = res.get("sources", [])
        retrieved_sources = [c.get("metadata", {}).get("source", "") for c in chunks]
        if not _source_in_sources(item.get("expected_context", ""), retrieved_sources):
            lines.append(
                f"| {idx} | {item['question'][:80]} | {item.get('expected_context', '')} |\n"
            )
            idx += 1
    if idx == 1:
        lines.append("| — | (Tất cả câu hỏi đều được retrieve đúng) | — |\n")

    lines.append("\n## 5. Khuyến nghị cải tiến\n")
    lines.append("- Đổi sang embedding thật (`BAAI/bge-m3` hoặc `sentence-transformers/all-MiniLM-L6-v2`) thay hash-trick khi môi trường có pip.\n")
    lines.append("- Tăng `CHUNK_SIZE` lên 1200 nếu retrieval trả về quá nhiều chunk nhiễu; giảm overlap xuống 50 để giảm trùng lặp.\n")
    lines.append("- Bật PageIndex API thật (cần đăng ký https://pageindex.ai/) để có fallback quality cao hơn cho query ngoài domain.\n")
    lines.append("- Dùng Jina Reranker (`JINA_API_KEY`) thay RRF — cross-encoder hiểu ngữ nghĩa tốt hơn reciprocal rank fusion.\n")
    lines.append("- Bật LLM thật qua OpenRouter (model `openai/gpt-4o-mini:free`) thay extractive fallback để có câu trả lời mạch lạc hơn.\n")

    RESULTS_PATH.write_text("".join(lines), encoding="utf-8")
    print(f"Wrote evaluation report to {RESULTS_PATH}")


# =============================================================================
# MAIN
# =============================================================================

def main() -> None:
    golden_dataset = load_golden_dataset()
    print(f"Loaded {len(golden_dataset)} golden Q&A pairs")

    print("\n[A] Running hybrid (semantic + BM25 + RRF + PageIndex fallback)...")
    hybrid_results = run_hybrid_config(golden_dataset, top_k=5, threshold=0.05)
    print(f"  → {len(hybrid_results)} results")

    print("\n[B] Running dense-only (no RRF, no fallback)...")
    dense_results = run_dense_only_config(golden_dataset, top_k=5)
    print(f"  → {len(dense_results)} results")

    hybrid_metrics = retrieval_metrics(hybrid_results, golden_dataset, k=5)
    dense_metrics = retrieval_metrics(dense_results, golden_dataset, k=5)
    gen_hybrid = generation_metrics(hybrid_results, golden_dataset)
    gen_dense = generation_metrics(dense_results, golden_dataset)

    print("\n[RAGAS] Trying RAGAS evaluation...")
    ragas_hybrid = evaluate_with_ragas(hybrid_results, golden_dataset)
    if not ragas_hybrid.get("available"):
        print("  → ragas not available, skipping")

    export_results(
        golden_dataset,
        hybrid_results,
        dense_results,
        hybrid_metrics,
        dense_metrics,
        gen_hybrid,
        gen_dense,
        ragas_hybrid,
    )


if __name__ == "__main__":
    main()