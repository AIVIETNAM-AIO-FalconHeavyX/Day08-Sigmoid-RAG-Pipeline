"""Task 2 - create metadata snapshots for the real Topic 7 books.

The original lab calls this a crawling task. For the book-review topic, the
equivalent landing data is a JSON record per supplied book: title, local source,
file size, and a short ingestion note. The full text remains in the book files
collected by Task 1 and is converted by Task 3.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

BOOK_DIR = Path(__file__).parent.parent / "data" / "landing" / "legal"
DATA_DIR = Path(__file__).parent.parent / "data" / "landing" / "news"
VALID_EXTENSIONS = {".pdf", ".docx", ".doc", ".epub"}


def setup_directory() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def _title_from_filename(path: Path) -> str:
    return path.stem.replace("_", " ").replace("-", " ").strip().title()


def build_book_snapshots() -> list[Path]:
    setup_directory()
    now = datetime.now(timezone.utc).isoformat()
    book_files = [
        path
        for path in sorted(BOOK_DIR.iterdir())
        if path.is_file() and path.suffix.lower() in VALID_EXTENSIONS
    ]
    if len(book_files) < 5:
        raise RuntimeError(f"Expected at least 5 book files in {BOOK_DIR}, found {len(book_files)}.")

    outputs: list[Path] = []
    for path in book_files:
        title = _title_from_filename(path)
        payload = {
            "url": f"local://data/landing/legal/{path.name}",
            "title": title,
            "author": "Unknown or embedded in source book",
            "date_crawled": now,
            "source_file": path.name,
            "file_size_bytes": path.stat().st_size,
            "content_markdown": (
                f"# {title}\n\n"
                f"Local source file: `{path.name}`.\n\n"
                "This JSON snapshot records a real book supplied for Topic 7. "
                "The full document is stored in `data/landing/legal/` and is "
                "converted to Markdown by Task 3 for retrieval. The snapshot is "
                "kept intentionally short and does not reproduce copyrighted "
                "book text. Before publishing the raw PDFs or converted full "
                "text, verify that the project has redistribution rights.\n\n"
                "Suggested review angles: main thesis, target reader, core "
                "concepts, practical examples, strengths, limitations, and "
                "questions a reader should ask while studying the book."
            ),
            "topic": "book_review",
        }
        output = DATA_DIR / f"{path.stem}.json"
        output.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        outputs.append(output)
    return outputs


if __name__ == "__main__":
    for path in build_book_snapshots():
        print(f"Created: {path}")
