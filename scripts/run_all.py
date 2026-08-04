"""End-to-end pipeline runner — chạy toàn bộ RAG từ raw data → evaluation.

Dùng để reproduce pipeline trước khi nộp bài, hoặc để coach verify nhanh.

Run:
    python -X utf8 scripts/run_all.py
"""

from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent


STEPS: list[tuple[str, list[str]]] = [
    ("Task 1 — Thu thập sách", ["-m", "src.task1_collect_legal_docs"]),
    ("Task 2 — Sinh news snapshots", ["-m", "src.task2_crawl_news"]),
    ("Task 3 — Convert sang markdown", ["-m", "src.task3_convert_markdown"]),
    ("Task 4 — Chunking + Indexing", ["-m", "src.task4_chunking_indexing"]),
    ("Task 9 — Retrieval pipeline smoke test", ["-m", "src.task9_retrieval_pipeline"]),
    ("Task 10 — Generation smoke test", ["-m", "src.task10_generation"]),
    ("Tests — Task 1-10 (35 test)", ["-m", "unittest", "tests.test_individual", "-v"]),
    ("Eval — A/B comparison", ["-m", "group_project.evaluation.eval_pipeline"]),
]


def run(label: str, args: list[str]) -> bool:
    print(f"\n{'='*70}\n▶ {label}\n{'='*70}")
    start = time.time()
    result = subprocess.run(
        [sys.executable, "-X", "utf8", *args],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
    )
    elapsed = time.time() - start
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    ok = result.returncode == 0
    status = "✅" if ok else "❌"
    print(f"\n{status} {label}  ({elapsed:.2f}s)")
    return ok


def main() -> int:
    print("📚 Book Review RAG Pipeline — End-to-End Runner")
    print(f"   Project root: {PROJECT_ROOT}")
    failures: list[str] = []
    for label, args in STEPS:
        if not run(label, args):
            failures.append(label)
    print("\n" + "=" * 70)
    if failures:
        print(f"❌ {len(failures)} step(s) failed:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("✅ All steps passed. Pipeline is ready for submission.")
    print("\nNext steps:")
    print("  1. streamlit run app.py                  (UI demo)")
    print("  2. python -X utf8 -m scripts.demo_server (CLI demo)")
    print("  3. cat group_project/evaluation/results.md (A/B report)")
    return 0


if __name__ == "__main__":
    sys.exit(main())