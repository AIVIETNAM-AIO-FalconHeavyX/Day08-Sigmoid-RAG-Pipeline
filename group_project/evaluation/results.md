# RAG Evaluation Results

## Framework

Checkpoint 5 Role 4 uses an offline retrieval-based evaluation harness. It is RAGAS-compatible in structure but avoids LLM judge calls until API keys and the full Task 9/10 pipeline are available.

## Overall Scores

| Metric | Config A: lexical BM25+TF-IDF top5 | Config B: lexical top1 | Delta |
| --- | --- | --- | --- |
| Faithfulness | 0.532 | 0.328 | +0.204 |
| Answer Relevance | 0.877 | 0.616 | +0.261 |
| Context Recall | 0.868 | 0.769 | +0.099 |
| Context Precision | 0.332 | 0.354 | -0.022 |
| Average | 0.652 | 0.517 | +0.135 |

## A/B Comparison Analysis

Config A retrieves up to five chunks using the Role 4 lexical search implementation. Config B restricts retrieval to the single highest lexical result. The comparison highlights whether broader evidence improves recall without overly diluting precision.

## Worst Performers

| # | Question | Faithfulness | Relevance | Recall | Failure Stage | Top Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | What should the RAG system do if asked about Shopee refund deadlines with this book corpus? | 0.467 | 0.643 | 0.500 | Retrieval | big-data-analytics.md |
| 2 | Which Python libraries are commonly associated with data mining tasks? | 0.444 | 0.800 | 0.444 | Retrieval | big-data-analytics.md |
| 3 | What are common stages in a data mining workflow? | 0.462 | 1.000 | 0.462 | Retrieval | big-data-analytics.md |

## Recommendations

1. Calibrate the final fallback threshold after Task 5 semantic scores are available.
2. Re-run this evaluation with real Task 9/10 generated answers before demo.
3. Replace heuristic metrics with RAGAS once API quota is available.
4. Keep unsupported-domain questions in the golden set to catch hallucinated answers.
