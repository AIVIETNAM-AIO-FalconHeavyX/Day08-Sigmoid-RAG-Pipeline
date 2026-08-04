"""Checkpoint 5 Role 4 RAG evaluation pipeline.

The full RAG generation path depends on Role 1/2/3 integration. This evaluator
therefore runs offline retrieval-based QA with the available lexical retriever
and exports RAG-style metrics that can be replaced by RAGAS once API keys and
the end-to-end pipeline are ready.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
import sys
from statistics import mean


PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

GOLDEN_DATASET_PATH = Path(__file__).parent / "golden_dataset.json"
RESULTS_PATH = Path(__file__).parent / "results.md"


def load_golden_dataset() -> list[dict]:
    with GOLDEN_DATASET_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def _tokens(text: str) -> set[str]:
    return {token for token in re.findall(r"\w+", text.lower()) if len(token) > 2}


def _safe_div(numerator: float, denominator: float) -> float:
    return numerator / denominator if denominator else 0.0


def _retrieve(query: str, top_k: int, config: str) -> list[dict]:
    from src.task6_lexical_search import lexical_search

    if config == "lexical_top1":
        return lexical_search(query, top_k=1)
    return lexical_search(query, top_k=top_k)


def _score_case(item: dict, results: list[dict]) -> dict:
    question_tokens = _tokens(item["question"])
    expected_tokens = _tokens(item["expected_answer"])
    context_text = "\n".join(result.get("content", "") for result in results)
    context_tokens = _tokens(context_text)
    expected_context = item.get("expected_context", "")

    if expected_context == "unsupported":
        context_recall = 1.0 if not results or not (expected_tokens & context_tokens) else 0.5
    else:
        context_recall = 1.0 if expected_context in context_text or any(
            expected_context in result.get("metadata", {}).get("source", "") for result in results
        ) else min(0.75, _safe_div(len(expected_tokens & context_tokens), len(expected_tokens)))

    context_precision = mean(
        [_safe_div(len(_tokens(result.get("content", "")) & (question_tokens | expected_tokens)), len(question_tokens | expected_tokens)) for result in results]
    ) if results else 0.0
    faithfulness = _safe_div(len(expected_tokens & context_tokens), len(expected_tokens))
    answer_relevance = _safe_div(len(question_tokens & context_tokens), len(question_tokens))
    average = mean([faithfulness, answer_relevance, context_recall, context_precision])

    return {
        "question": item["question"],
        "faithfulness": round(faithfulness, 3),
        "answer_relevance": round(answer_relevance, 3),
        "context_recall": round(context_recall, 3),
        "context_precision": round(context_precision, 3),
        "average": round(average, 3),
        "retrieved": len(results),
        "top_source": results[0].get("metadata", {}).get("source", "none") if results else "none",
    }


def evaluate_config(golden_dataset: list[dict], config: str, top_k: int = 5) -> dict:
    case_scores = []
    for item in golden_dataset:
        results = _retrieve(item["question"], top_k=top_k, config=config)
        case_scores.append(_score_case(item, results))

    metrics = ["faithfulness", "answer_relevance", "context_recall", "context_precision", "average"]
    summary = {metric: round(mean(case[metric] for case in case_scores), 3) for metric in metrics}
    return {"summary": summary, "cases": case_scores}


def compare_configs(golden_dataset: list[dict]) -> dict:
    return {
        "lexical_bm25_tfidf_top5": evaluate_config(golden_dataset, "lexical_bm25_tfidf", top_k=5),
        "lexical_top1": evaluate_config(golden_dataset, "lexical_top1", top_k=1),
    }


def export_results(comparison: dict) -> None:
    config_a = comparison["lexical_bm25_tfidf_top5"]
    config_b = comparison["lexical_top1"]
    rows = []
    for metric in ["faithfulness", "answer_relevance", "context_recall", "context_precision", "average"]:
        a_score = config_a["summary"][metric]
        b_score = config_b["summary"][metric]
        rows.append(f"| {metric.replace('_', ' ').title()} | {a_score:.3f} | {b_score:.3f} | {a_score - b_score:+.3f} |")

    worst = sorted(config_a["cases"], key=lambda case: case["average"])[:3]
    worst_rows = [
        f"| {index} | {case['question']} | {case['faithfulness']:.3f} | {case['answer_relevance']:.3f} | {case['context_recall']:.3f} | Retrieval | {case['top_source']} |"
        for index, case in enumerate(worst, 1)
    ]

    content = "\n".join([
        "# RAG Evaluation Results",
        "",
        "## Framework",
        "",
        "Checkpoint 5 Role 4 uses an offline retrieval-based evaluation harness. It is RAGAS-compatible in structure but avoids LLM judge calls until API keys and the full Task 9/10 pipeline are available.",
        "",
        "## Overall Scores",
        "",
        "| Metric | Config A: lexical BM25+TF-IDF top5 | Config B: lexical top1 | Delta |",
        "| --- | --- | --- | --- |",
        *rows,
        "",
        "## A/B Comparison Analysis",
        "",
        "Config A retrieves up to five chunks using the Role 4 lexical search implementation. Config B restricts retrieval to the single highest lexical result. The comparison highlights whether broader evidence improves recall without overly diluting precision.",
        "",
        "## Worst Performers",
        "",
        "| # | Question | Faithfulness | Relevance | Recall | Failure Stage | Top Source |",
        "| --- | --- | --- | --- | --- | --- | --- |",
        *worst_rows,
        "",
        "## Recommendations",
        "",
        "1. Calibrate the final fallback threshold after Task 5 semantic scores are available.",
        "2. Re-run this evaluation with real Task 9/10 generated answers before demo.",
        "3. Replace heuristic metrics with RAGAS once API quota is available.",
        "4. Keep unsupported-domain questions in the golden set to catch hallucinated answers.",
        "",
    ])
    RESULTS_PATH.write_text(content, encoding="utf-8")


def main() -> int:
    golden_dataset = load_golden_dataset()
    comparison = compare_configs(golden_dataset)
    export_results(comparison)
    print(f"Evaluated {len(golden_dataset)} golden cases")
    print(f"Wrote {RESULTS_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
