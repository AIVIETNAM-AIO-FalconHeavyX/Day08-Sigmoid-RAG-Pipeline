"""Task 1 - collect real book files for Topic 7.

This task uses locally supplied books instead of synthetic reader guides. The
default zip path matches the file shared for this lab run; set BOOK_ZIP_PATH to
use a different archive.
"""

from __future__ import annotations

import os
import re
import zipfile
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data" / "landing" / "legal"
DEFAULT_ZIP_PATH = Path(r"C:\Users\anguy\Downloads\drive-download-20260803T083330Z-1-001.zip")
VALID_EXTENSIONS = {".pdf", ".docx", ".doc", ".epub"}


def setup_directory() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def _safe_filename(name: str) -> str:
    filename = Path(name).name
    filename = re.sub(r"[^A-Za-z0-9._ -]+", "-", filename).strip(" .")
    filename = re.sub(r"\s+", "_", filename)
    return filename or "book.pdf"


def _resolve_zip_path(zip_path: str | Path | None = None) -> Path | None:
    candidate = zip_path or os.environ.get("BOOK_ZIP_PATH")
    if candidate:
        path = Path(candidate)
        return path if path.exists() else None
    return DEFAULT_ZIP_PATH if DEFAULT_ZIP_PATH.exists() else None


def collect_book_files(zip_path: str | Path | None = None) -> list[Path]:
    """Extract real book files from a local zip, or validate existing files."""
    setup_directory()
    archive_path = _resolve_zip_path(zip_path)
    outputs: list[Path] = []

    if archive_path:
        with zipfile.ZipFile(archive_path) as archive:
            for entry in archive.infolist():
                if entry.is_dir():
                    continue
                suffix = Path(entry.filename).suffix.lower()
                if suffix not in VALID_EXTENSIONS:
                    continue
                output = DATA_DIR / _safe_filename(entry.filename)
                with archive.open(entry) as source, output.open("wb") as target:
                    target.write(source.read())
                outputs.append(output)

    if not outputs:
        outputs = [
            path
            for path in sorted(DATA_DIR.iterdir())
            if path.is_file() and path.suffix.lower() in VALID_EXTENSIONS
        ]

    if len([path for path in outputs if path.suffix.lower() in {".pdf", ".docx", ".doc"}]) < 3:
        raise RuntimeError(
            "Task 1 needs at least 3 PDF/DOC/DOCX files in data/landing/legal. "
            "Provide BOOK_ZIP_PATH or add files manually."
        )
    return outputs


if __name__ == "__main__":
    for path in collect_book_files():
        print(f"Collected: {path}")
