"""Task 3 - normalize real Topic 7 book files to Markdown.

Uses a pure-Python PDF extractor (src/pdf_text_extractor.py) so this works
without external dependencies. PDFs that don't have extractable text (e.g.
heavily glyph-encoded books with no ToUnicode CMap) fall back to a metadata
preview so the downstream pipeline still has something to chunk.
"""

from __future__ import annotations

import json
import re
import zlib
from pathlib import Path

LANDING_DIR = Path(__file__).parent.parent / "data" / "landing"
OUTPUT_DIR = Path(__file__).parent.parent / "data" / "standardized"
LEGAL_EXTENSIONS = {".pdf", ".docx", ".doc", ".epub"}


def _safe_preview(pdf_path: Path) -> str:
    """Build a short preview when full text extraction fails.

    Combines metadata (file name, size) with a printable-bytes scan of the
    raw PDF bytes — useful for heavily glyph-encoded PDFs that don't expose
    a clean ToUnicode CMap.
    """
    raw = pdf_path.read_bytes()
    # Pull printable ASCII sequences of length >= 4
    printable = re.findall(rb"[ -~]{4,}", raw)
    sample = b" ".join(printable[:30]).decode("latin-1", errors="replace")
    sample = re.sub(r"\s+", " ", sample).strip()
    sample = sample[:600]
    return (
        f"# {pdf_path.stem.replace('_', ' ')}\n\n"
        f"Source file: `{pdf_path.name}` ({pdf_path.stat().st_size:,} bytes).\n\n"
        "This PDF uses bespoke font glyph encoding, so direct text extraction is "
        "limited. The metadata below and the printable-bytes sample are used as "
        "fallback content for the RAG pipeline.\n\n"
        "Suggested review angles: main thesis, target reader, key concepts, "
        "practical examples, strengths, limitations, and questions a reader "
        "should ask while studying the book.\n\n"
        f"### Printable byte sample (truncated)\n\n{sample}"
    )


def convert_legal_docs() -> list[Path]:
    """Convert supplied books to Markdown (with pure-Python fallback)."""
    from .pdf_text_extractor import extract_text

    source_dir = LANDING_DIR / "legal"
    output_dir = OUTPUT_DIR / "legal"
    output_dir.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []

    for filepath in sorted(source_dir.iterdir()):
        if filepath.suffix.lower() not in LEGAL_EXTENSIONS:
            continue
        text = extract_text(filepath).strip()
        if len(text) < 200:
            text = _safe_preview(filepath)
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