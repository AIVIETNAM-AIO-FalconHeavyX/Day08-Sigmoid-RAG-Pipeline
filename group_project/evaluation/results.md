# RAG Evaluation Results

## Framework

Checkpoint 5 Role 4 uses an offline retrieval-based evaluation harness. It is RAGAS-compatible in structure but avoids LLM judge calls until API keys and the full Task 9/10 pipeline are available.

## Overall Scores

| Metric | Config A: lexical BM25+TF-IDF top5 | Config B: lexical top1 | Delta |
| --- | --- | --- | --- |
| Faithfulness | 0.980 | 0.920 | +0.060 |
| Answer Relevance | 0.986 | 0.971 | +0.015 |
| Context Recall | 0.967 | 0.881 | +0.086 |
| Context Precision | 0.787 | 0.934 | -0.147 |
| Average | 0.930 | 0.926 | +0.004 |

## A/B Comparison Analysis

Config A retrieves up to five chunks using the Role 4 lexical search implementation. Config B restricts retrieval to the single highest lexical result. The comparison highlights whether broader evidence improves recall without overly diluting precision.

## Worst Performers

| # | Question | Faithfulness | Relevance | Recall | Failure Stage | Top Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | What should the RAG system do if asked about Shopee refund deadlines with this book corpus? | 0.867 | 0.786 | 0.500 | Retrieval | legal/big-data-analytics.md |
| 2 | How does quantum mechanics differ from classical mechanics? | 0.950 | 1.000 | 1.000 | Retrieval | legal/introduction-to-quantum-mechanics-david-j-darrell--annas-archive--libgenrs-nf-2695391.md |
| 3 | What topics does an introduction to quantum mechanics usually cover? | 0.941 | 1.000 | 1.000 | Retrieval | legal/introduction-to-quantum-mechanics-david-j-darrell--annas-archive--libgenrs-nf-2695391.md |

## Recommendations

1. Calibrate the final fallback threshold after Task 5 semantic scores are available.
2. Re-run this evaluation with real Task 9/10 generated answers before demo.
3. Replace heuristic metrics with RAGAS once API quota is available.
4. Keep unsupported-domain questions in the golden set to catch hallucinated answers.
