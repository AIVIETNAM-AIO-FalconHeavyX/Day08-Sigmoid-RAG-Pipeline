"""Task 3 - normalize real Topic 7 book files to Markdown."""

from __future__ import annotations

import json
from pathlib import Path

LANDING_DIR = Path(__file__).parent.parent / "data" / "landing"
OUTPUT_DIR = Path(__file__).parent.parent / "data" / "standardized"
LEGAL_EXTENSIONS = {".pdf", ".docx", ".doc", ".epub"}


def convert_legal_docs() -> list[Path]:
    """Convert supplied books with MarkItDown."""
    try:
        from markitdown import MarkItDown
    except ImportError as exc:
        raise RuntimeError('Install "markitdown[pdf]" before converting real book files.') from exc

    source_dir = LANDING_DIR / "legal"
    output_dir = OUTPUT_DIR / "legal"
    output_dir.mkdir(parents=True, exist_ok=True)
    converter = MarkItDown()
    outputs: list[Path] = []

    for filepath in sorted(source_dir.iterdir()):
        if filepath.suffix.lower() not in LEGAL_EXTENSIONS:
            continue
        result = converter.convert(str(filepath))
        text = result.text_content.strip()
        if len(text) < 200:
            raise ValueError(f"No useful text extracted from {filepath}")
        output = output_dir / f"{filepath.stem}.md"
        header = (
            "---\n"
            f"source_file: {filepath.name}\n"
            "doc_type: full_book\n"
            "topic: book_review\n"
            "copyright_note: local ingestion only; verify redistribution rights before publishing\n"
            "---\n\n"
        )
        output.write_text(header + text + "\n", encoding="utf-8")
        outputs.append(output)
    return outputs


def convert_news_articles() -> list[Path]:
    """Normalize JSON book snapshots and preserve source metadata."""
    source_dir = LANDING_DIR / "news"
    output_dir = OUTPUT_DIR / "news"
    output_dir.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []

    for filepath in sorted(source_dir.glob("*.json")):
        data = json.loads(filepath.read_text(encoding="utf-8"))
        content = data.get("content_markdown") or data.get("content", "")
        if len(content.strip()) < 100:
            raise ValueError(f"Insufficient snapshot content in {filepath}")
        output = output_dir / f"{filepath.stem}.md"
        header = (
            "---\n"
            f"title: {data.get('title', 'Untitled')}\n"
            f"source_url: {data.get('url', '')}\n"
            f"source_file: {data.get('source_file', '')}\n"
            f"date_crawled: {data.get('date_crawled', '')}\n"
            "doc_type: book_metadata\n"
            "topic: book_review\n"
            "---\n\n"
        )
        output.write_text(header + content.strip() + "\n", encoding="utf-8")
        outputs.append(output)
    return outputs


def convert_all() -> list[Path]:
    outputs = convert_legal_docs() + convert_news_articles()
    print(f"Normalized {len(outputs)} documents into {OUTPUT_DIR}")
    return outputs


if __name__ == "__main__":
    convert_all()
