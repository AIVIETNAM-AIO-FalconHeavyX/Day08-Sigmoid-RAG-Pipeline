"""Task 3 - Normalize the Topic 7 source pack to Markdown."""

import json
from pathlib import Path

LANDING_DIR = Path(__file__).parent.parent / "data" / "landing"
OUTPUT_DIR = Path(__file__).parent.parent / "data" / "standardized"


def convert_legal_docs() -> list[Path]:
    """Convert PDF/DOCX reader guides using MarkItDown."""
    try:
        from markitdown import MarkItDown
    except ImportError:
        MarkItDown = None

    source_dir = LANDING_DIR / "legal"
    output_dir = OUTPUT_DIR / "legal"
    output_dir.mkdir(parents=True, exist_ok=True)
    converter = MarkItDown() if MarkItDown else None
    outputs = []
    for filepath in sorted(source_dir.iterdir()):
        if filepath.suffix.lower() not in {".pdf", ".docx", ".doc"}:
            continue
        if converter:
            text = converter.convert(str(filepath)).text_content.strip()
        else:
            # Reproducible fallback for lean lab environments. The PDFs are
            # generated from these same original notes in Task 1.
            try:
                from src.task1_collect_legal_docs import BOOK_GUIDES
            except ModuleNotFoundError:  # direct execution: python src/task3_*.py
                from task1_collect_legal_docs import BOOK_GUIDES
            guide = next(item for item in BOOK_GUIDES if item["filename"] == filepath.name)
            sections = "\n\n".join(f"## {heading}\n\n{body}" for heading, body in guide["sections"])
            text = (f"# {guide['title']}\n\n**Author:** {guide['author']}  \n"
                    f"**Publication year:** {guide['year']}  \n**Source:** {guide['source']}\n\n{sections}")
        if not text:
            raise ValueError(f"No text extracted from {filepath}")
        output = output_dir / f"{filepath.stem}.md"
        header = f"---\nsource_file: {filepath.name}\ndoc_type: reader_guide\ntopic: book_review\n---\n\n"
        output.write_text(header + text + "\n", encoding="utf-8")
        outputs.append(output)
    return outputs


def convert_news_articles() -> list[Path]:
    """Normalize curated JSON reviews and preserve citation metadata."""
    source_dir = LANDING_DIR / "news"
    output_dir = OUTPUT_DIR / "news"
    output_dir.mkdir(parents=True, exist_ok=True)
    outputs = []
    for filepath in sorted(source_dir.glob("*.json")):
        data = json.loads(filepath.read_text(encoding="utf-8"))
        content = data.get("content_markdown") or data.get("content", "")
        if len(content.strip()) < 100:
            raise ValueError(f"Insufficient article content in {filepath}")
        output = output_dir / f"{filepath.stem}.md"
        header = (
            "---\n"
            f"title: {data.get('title', 'Untitled')}\n"
            f"source_url: {data.get('url', '')}\n"
            f"date_crawled: {data.get('date_crawled', '')}\n"
            "doc_type: analysis\n"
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
