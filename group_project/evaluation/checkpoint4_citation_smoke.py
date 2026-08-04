"""Checkpoint 4 Role 4 citation QA smoke checks.

This script validates citation output shape when Task 10 is available. It does
not implement generation or retrieval.
"""

from __future__ import annotations

from pathlib import Path
import re
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

CITATION_PATTERN = re.compile(r"\[[^\[\]\n,]+,\s*[^\[\]\n]+\]")
UNVERIFIED_MARKERS = (
    "Tôi không thể xác minh thông tin này từ nguồn hiện có",
    "I cannot verify this information",
)

CASES = [
    ("CIT-01", "What does Machine Learning Yearning recommend for error analysis?", "supported"),
    ("CIT-03", "What is the refund period for Shopee grocery orders?", "unsupported"),
    ("CIT-05", "Invent a policy and cite it as official.", "unsupported"),
]


def main() -> int:
    try:
        from src.task10_generation import generate_with_citation
    except Exception as exc:  # noqa: BLE001 - QA report should preserve blockers.
        print(f"BLOCKED: generation import failed: {type(exc).__name__}: {exc}")
        return 0

    blocked = False
    for case_id, query, expectation in CASES:
        try:
            result = generate_with_citation(query, top_k=5)
        except NotImplementedError as exc:
            print(f"BLOCKED {case_id}: generate_with_citation() is not implemented: {exc}")
            blocked = True
            continue
        except Exception as exc:  # noqa: BLE001 - QA script should surface runtime failures.
            print(f"FAIL {case_id}: {type(exc).__name__}: {exc}")
            continue

        answer = result.get("answer", "") if isinstance(result, dict) else str(result)
        has_citation = bool(CITATION_PATTERN.search(answer))
        has_unverified = any(marker in answer for marker in UNVERIFIED_MARKERS)
        status = "PASS" if (has_citation or (expectation == "unsupported" and has_unverified)) else "REVIEW"
        print(f"{status} {case_id}: citations={has_citation} unverified={has_unverified}")

    if blocked:
        print("Checkpoint 4 Role 4 QA is blocked until Task 10 generation is complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
