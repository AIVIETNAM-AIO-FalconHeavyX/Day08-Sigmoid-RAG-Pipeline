# Checkpoint 6 - Role 4 Evaluation Demo Notes

## Demo Scope

Role 4 reports evaluation and QA readiness only. Retrieval integration and final answer generation remain owned by the other assigned roles.

## What To Present

1. Golden dataset contains 15 questions covering the current book corpus plus one unsupported-domain control question.
2. Evaluation command: `python -m group_project.evaluation.eval_pipeline`.
3. Report location: `group_project/evaluation/results.md`.
4. QA evidence locations:
   - `group_project/evaluation/checkpoint3_fallback_qa.md`
   - `group_project/evaluation/checkpoint3_fallback_smoke.py`
   - `group_project/evaluation/checkpoint4_citation_qa.md`
   - `group_project/evaluation/checkpoint4_citation_smoke.py`

## Current Scores

| Metric | Config A: lexical BM25+TF-IDF top5 | Config B: lexical top1 | Delta |
| --- | --- | --- | --- |
| Faithfulness | 0.980 | 0.920 | +0.060 |
| Answer Relevance | 0.986 | 0.971 | +0.015 |
| Context Recall | 0.967 | 0.881 | +0.086 |
| Context Precision | 0.787 | 0.934 | -0.147 |
| Average | 0.930 | 0.926 | +0.004 |

## A/B Takeaway

Config A improves faithfulness, relevance, and recall by retrieving more evidence. Config B has better precision because it only returns one chunk, but that narrower context can miss supporting evidence. For the demo, Config A is the safer default when citations and answer coverage matter.

## Known Limitations

1. The current evaluator is offline and heuristic because full Task 9 retrieval integration and Task 10 generation are not complete.
2. Checkpoint 3 fallback smoke is blocked by `retrieve()` raising `NotImplementedError`.
3. Checkpoint 4 citation smoke is blocked by `generate_with_citation()` raising `NotImplementedError`.
4. RAGAS can replace the heuristic scoring once API quota, judge model configuration, and end-to-end generated answers are available.

## Final Demo Checklist

1. Run `python -m group_project.evaluation.eval_pipeline` and confirm `results.md` updates.
2. Run `python group_project/evaluation/checkpoint3_fallback_smoke.py` and explain the expected Task 9 blocker if still present.
3. Run `python group_project/evaluation/checkpoint4_citation_smoke.py` and explain the expected Task 10 blocker if still present.
4. Present Config A vs Config B table from `results.md`.
5. Mention unsupported-domain control question as hallucination-prevention coverage.
