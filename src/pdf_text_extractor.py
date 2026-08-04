"""Pure-Python PDF text extractor (stdlib only).

Designed for the book PDFs in `data/landing/legal/`. Supports two encodings:

1. Literal strings: `(text) Tj`, `[(text) ...] TJ` (used by our small PDFs).
2. Hex strings: `<00AB> Tj` — decoded through the font's /ToUnicode CMap
   (used by the larger book PDFs).

If neither decoder yields > 200 characters the caller should treat the PDF
as "no text extracted" and fall back to metadata-only content.
"""

from __future__ import annotations

import re
import zlib
from pathlib import Path


_STREAM_RE = re.compile(rb"stream\r?\n(.*?)endstream", re.DOTALL)
_TJ_PATTERN = re.compile(r"\((?:\\.|[^\\()])*\)\s*(?:Tj|TJ|')")
_HEX_TJ_PATTERN = re.compile(r"<([0-9A-Fa-f\s]+)>\s*Tj")


def _un_escape_pdf_string(inner: str) -> str:
    return (
        inner.replace(r"\(", "(")
        .replace(r"\)", ")")
        .replace(r"\\", "\\")
    )


def _extract_literal_text(content: str) -> str:
    pieces: list[str] = []
    for match in _TJ_PATTERN.finditer(content):
        literal = match.group(0)
        literal = re.sub(r"\s*(Tj|TJ|')\s*$", "", literal)
        if literal.startswith("(") and literal.endswith(")"):
            inner = literal[1:-1]
            pieces.append(_un_escape_pdf_string(inner))
    return " ".join(pieces)


def _parse_bfchar_pairs(cmap_body: str) -> dict[int, str]:
    """Parse `bfchar` blocks inside a ToUnicode CMap stream."""
    mapping: dict[int, str] = {}
    block_re = re.compile(r"beginbfchar(.*?)endbfchar", re.DOTALL)
    line_re = re.compile(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>")
    for block in block_re.finditer(cmap_body):
        for line in line_re.finditer(block.group(1)):
            src_hex, dst_hex = line.group(1), line.group(2)
            try:
                src_bytes = bytes.fromhex(src_hex)
                dst_bytes = bytes.fromhex(dst_hex)
            except ValueError:
                continue
            if len(src_bytes) >= 2 and len(src_bytes) <= 4:
                src_int = int.from_bytes(src_bytes, "big")
                try:
                    mapping[src_int] = dst_bytes.decode("utf-16-be", errors="replace")
                except UnicodeDecodeError:
                    pass
    return mapping


def _parse_bfrange_ranges(cmap_body: str) -> dict[int, str]:
    """Parse `bfrange` blocks: `<srcStart> <srcEnd> <dstStart>` etc."""
    mapping: dict[int, str] = {}
    block_re = re.compile(r"beginbfrange(.*?)endbfrange", re.DOTALL)
    line_re = re.compile(r"<([0-9A-Fa-f]+)>\s+<([0-9A-Fa-f]+)>\s+<([0-9A-Fa-f]+)>")
    for block in block_re.finditer(cmap_body):
        for line in line_re.finditer(block.group(1)):
            start_hex, end_hex, dst_start_hex = line.groups()
            try:
                start = int.from_bytes(bytes.fromhex(start_hex), "big")
                end = int.from_bytes(bytes.fromhex(end_hex), "big")
                dst_start = int.from_bytes(bytes.fromhex(dst_start_hex), "big")
            except ValueError:
                continue
            span = end - start
            if span < 0 or span > 4096:
                continue
            for offset in range(span + 1):
                src_int = start + offset
                dst_int = dst_start + offset
                try:
                    src_bytes = src_int.to_bytes(2, "big")
                    mapping[src_int] = "".join(
                        chr(b) for b in dst_int.to_bytes(4, "big") if b
                    )
                except OverflowError:
                    pass
                _ = src_bytes  # silence linter
    return mapping


def _parse_tounicode_cmap(cmap_text: str) -> dict[int, str]:
    """Combine bfchar + bfrange into one mapping dict."""
    mapping = _parse_bfchar_pairs(cmap_text)
    mapping.update(_parse_bfrange_ranges(cmap_text))
    return mapping


def _extract_hex_text(content: str, cmap: dict[int, str] | None) -> str:
    pieces: list[str] = []
    for match in _HEX_TJ_PATTERN.finditer(content):
        hex_str = re.sub(r"\s+", "", match.group(1))
        try:
            raw_bytes = bytes.fromhex(hex_str)
        except ValueError:
            continue
        if len(raw_bytes) == 2:
            glyph_int = int.from_bytes(raw_bytes, "big")
            if cmap and glyph_int in cmap:
                pieces.append(cmap[glyph_int])
            # Without cmap, we cannot decode; skip silently.
    return "".join(pieces)


def _decompress(payload: bytes) -> bytes:
    try:
        return zlib.decompress(payload)
    except zlib.error:
        return payload


def extract_text(pdf_path: str | Path) -> str:
    """Best-effort text extraction (literal + CMap-decoded hex)."""
    raw = Path(pdf_path).read_bytes()

    # Pre-scan all ToUnicode CMap streams once.
    cmaps: list[dict[int, str]] = []
    obj_re = re.compile(rb"(\d+) 0 obj\b(.*?)endobj", re.DOTALL)
    for obj_match in obj_re.finditer(raw):
        body = obj_match.group(2)
        if b"/ToUnicode" in body:
            # find the associated stream
            header_end = body.find(b"stream")
            if header_end < 0:
                continue
            stream_header = body[:header_end].decode("latin-1", errors="replace")
            content_search = re.search(r"/Length\s+(\d+)", stream_header)
            if not content_search:
                continue
            length = int(content_search.group(1))
            start = body.find(b"\n", header_end) + 1
            payload = body[start : start + length]
            text = payload.decode("latin-1", errors="replace")
            cmap = _parse_tounicode_cmap(text)
            if cmap:
                cmaps.append(cmap)

    pages_text: list[str] = []
    for stream_match in _STREAM_RE.finditer(raw):
        payload = stream_match.group(1).rstrip(b"\r\n")
        decompressed = _decompress(payload)
        content = decompressed.decode("latin-1", errors="replace")
        literal = _extract_literal_text(content)
        if literal.strip():
            pages_text.append(literal)
            continue
        # Try hex TJ with ToUnicode CMap
        for cmap in cmaps:
            hex_text = _extract_hex_text(content, cmap)
            if hex_text.strip():
                pages_text.append(hex_text)
                break
    return "\n\n".join(pages_text).strip()


if __name__ == "__main__":
    import sys

    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        "data/landing/legal/machine-learning-yearning.pdf"
    )
    text = extract_text(target)
    print(f"Extracted {len(text)} chars from {target}")
    print(text[:500])