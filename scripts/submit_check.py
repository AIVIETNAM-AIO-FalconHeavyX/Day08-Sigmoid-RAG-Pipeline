"""Pre-submission checklist — verify tất cả deliverable có mặt đúng chỗ.

Chạy script này trước khi commit/push. In ra ✅ / ❌ cho từng mục.

Run:
    python -X utf8 scripts/submit_check.py
"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

CHECKS: list[tuple[str, bool, str]] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    CHECKS.append((label, ok, detail))


def count_files(path: Path, suffix: str) -> int:
    return len(list(path.glob(f"*{suffix}")))


def main() -> int:
    # 1) data/landing/legal
    legal_dir = PROJECT_ROOT / "data" / "landing" / "legal"
    n_pdf = count_files(legal_dir, ".pdf")
    check("data/landing/legal ≥ 3 PDF/DOCX", n_pdf >= 3, f"có {n_pdf} file PDF")

    # 2) data/landing/news
    news_dir = PROJECT_ROOT / "data" / "landing" / "news"
    n_json = count_files(news_dir, ".json")
    check("data/landing/news ≥ 5 JSON snapshot", n_json >= 5, f"có {n_json} file JSON")

    # 3) data/standardized
    std_dir = PROJECT_ROOT / "data" / "standardized"
    n_md = len(list(std_dir.rglob("*.md")))
    check("data/standardized có .md files", n_md >= 5, f"có {n_md} file .md")

    # 4) chroma_db
    chroma = PROJECT_ROOT / "chroma_db" / "chroma.sqlite"
    check("chroma_db/chroma.sqlite tồn tại", chroma.exists(),
          f"{chroma.stat().st_size:,} bytes" if chroma.exists() else "missing")

    # 5) src files
    for n in range(1, 11):
        path = PROJECT_ROOT / "src" / f"task{n}_*.py"
        matches = list(PROJECT_ROOT.glob(f"src/task{n}_*.py"))
        check(f"src/task{n}_*.py tồn tại", len(matches) >= 1)

    # 6) pytest
    print("\nRunning tests/test_individual.py ...")
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromName("tests.test_individual")
    import io
    runner = unittest.TextTestRunner(verbosity=0, stream=io.StringIO())
    result = runner.run(suite)
    check("tests/test_individual.py pass", result.wasSuccessful(),
          f"{result.testsRun - len(result.skipped)} pass / {len(result.skipped)} skip / {len(result.failures) + len(result.errors)} fail")

    # 7) golden_dataset.json
    gd_path = PROJECT_ROOT / "group_project" / "evaluation" / "golden_dataset.json"
    if gd_path.exists():
        try:
            n_qa = len(json.loads(gd_path.read_text(encoding="utf-8")))
            check("golden_dataset.json ≥ 15 Q&A", n_qa >= 15, f"có {n_qa} cặp")
        except Exception as exc:
            check("golden_dataset.json hợp lệ", False, str(exc))
    else:
        check("golden_dataset.json tồn tại", False)

    # 8) eval_pipeline.py + results.md
    eval_path = PROJECT_ROOT / "group_project" / "evaluation" / "eval_pipeline.py"
    res_path = PROJECT_ROOT / "group_project" / "evaluation" / "results.md"
    check("eval_pipeline.py tồn tại", eval_path.exists())
    check("results.md tồn tại", res_path.exists())

    # 9) app.py
    app_path = PROJECT_ROOT / "app.py"
    check("app.py tồn tại (Streamlit chatbot)", app_path.exists())

    # 10) scripts (bonus)
    for f in ["create_sample_books.py", "run_all.py", "demo_server.py", "demo_index.html", "submit_check.py"]:
        path = PROJECT_ROOT / "scripts" / f
        check(f"scripts/{f}", path.exists())

    # 11) README + LAB_GUIDE (đã có sẵn trong repo)
    check("group_project/README.md updated", (PROJECT_ROOT / "group_project" / "README.md").stat().st_size > 1000)

    # Print report
    print("\n" + "=" * 70)
    print("📋 SUBMISSION CHECKLIST")
    print("=" * 70)
    ok_count = 0
    fail_count = 0
    for label, ok, detail in CHECKS:
        icon = "✅" if ok else "❌"
        suffix = f"  — {detail}" if detail else ""
        print(f"{icon} {label}{suffix}")
        if ok:
            ok_count += 1
        else:
            fail_count += 1
    print(f"\nTổng: {ok_count} ✅ / {fail_count} ❌  /  {len(CHECKS)} mục")

    if fail_count:
        print("\n⚠ Một số mục chưa pass. Xem danh sách ❌ ở trên và fix trước khi nộp.")
        return 1
    print("\n🎉 Tất cả checks pass. Project sẵn sàng để commit + nộp bài.")
    return 0


if __name__ == "__main__":
    sys.exit(main())