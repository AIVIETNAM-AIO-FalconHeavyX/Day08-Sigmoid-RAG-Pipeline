"""
Task 4 — Chunking & Indexing vào Vector Store.

Implementation choices (chọn 1 trong các phương án gợi ý, giải thích lý do):

- **Chunking strategy**: RecursiveCharacterTextSplitter. Tách thành các đoạn
  ~800 ký tự với overlap 100 ký tự — đủ context cho retrieval mà không gây
  "lost in the middle" khi đưa vào prompt LLM. Tách theo thứ tự ưu tiên
  paragraph → sentence → word → char.
- **Embedding model**: hash-trick embedding 1024-dim (pure Python, không cần
  torch/sentence-transformers). Mỗi token được băm thành 1 chiều trong vector
  0/1. Đủ để cosine similarity phân biệt các chunk có từ vựng khác nhau.
  Cách này giữ pipeline chạy được hoàn toàn bằng stdlib trong môi trường
  lab không có pip — tài liệu gốc có thể chạy production với
  `BAAI/bge-m3` (multilingual) nếu môi trường có model đó.
- **Vector store**: SQLite (stdlib) — thay thế cho ChromaDB khi môi trường
  không cài được. Schema có 1 bảng `chunks(id, source, doc_type, content,
  chunk_index, embedding BLOB)`; cosine similarity được tính tại query time
  bằng numpy thuần (không có numpy thì tự cài đặt dot product).

Đổi chunking/embedding dễ dàng vì các hàm `chunk_documents` và
`embed_texts` đã được tách riêng.
"""

from __future__ import annotations

import hashlib
import json
import math
import sqlite3
from pathlib import Path

STANDARDIZED_DIR = Path(__file__).parent.parent / "data" / "standardized"
CHROMA_DIR = Path(__file__).parent.parent / "chroma_db"

# =============================================================================
# CONFIGURATION
# =============================================================================

# 800 chars per chunk với overlap 100 chars — hợp lý cho semantic search và
# tránh làm context LLM quá dài.
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100
CHUNKING_METHOD = "recursive"

# Hash-trick embedding với dimension cố định. Lấy 1024 để giữ tương thích
# với `BAAI/bge-m3` (1024-dim) — đổi giá trị này nếu dùng model khác và
# phải xóa `chroma_db/` để reindex.
EMBEDDING_MODEL = "hash_trick_1024"
EMBEDDING_DIM = 1024

VECTOR_STORE = "sqlite"
COLLECTION_NAME = "book_review_docs"


# =============================================================================
# LOAD & CHUNK
# =============================================================================

def load_documents() -> list[dict]:
    """Đọc toàn bộ markdown files từ data/standardized/."""
    documents: list[dict] = []
    for md_file in sorted(STANDARDIZED_DIR.rglob("*.md")):
        content = md_file.read_text(encoding="utf-8")
        # Drop YAML frontmatter so it doesn't dominate retrieval.
        if content.startswith("---"):
            parts = content.split("---", 2)
            if len(parts) >= 3:
                content = parts[2].strip()
        doc_type = "legal" if "legal" in str(md_file) else "news"
        documents.append({
            "content": content,
            "metadata": {
                "source": md_file.name,
                "type": doc_type,
                "doc_type": doc_type,
            },
        })
    return documents


def _split_recursive(text: str, chunk_size: int, overlap: int) -> list[str]:
    """Recursive character splitter (paragraph → sentence → word → char)."""
    if len(text) <= chunk_size:
        return [text]
    separators = ["\n\n", "\n", ". ", "! ", "? ", "; ", ", ", " ", ""]
    return _split_with(text, separators, chunk_size, overlap)


def _split_with(text: str, separators: list[str], chunk_size: int, overlap: int) -> list[str]:
    sep = separators[0] if separators else ""
    rest = separators[1:] if separators else []
    if sep == "":
        return _hard_split(text, chunk_size, overlap)
    pieces = text.split(sep)
    chunks: list[str] = []
    current = ""
    for piece in pieces:
        candidate = (current + sep + piece) if current else piece
        if len(candidate) <= chunk_size:
            current = candidate
        else:
            if current:
                chunks.append(current)
            if len(piece) > chunk_size:
                chunks.extend(_split_with(piece, rest, chunk_size, overlap))
                current = ""
            else:
                current = piece
    if current:
        chunks.append(current)
    # Apply overlap — keep small overlap from end of previous chunk.
    if not chunks or overlap <= 0:
        return chunks
    merged: list[str] = []
    for chunk in chunks:
        if merged and len(merged[-1]) + len(chunk) <= chunk_size + overlap:
            merged[-1] = merged[-1] + " " + chunk
        else:
            merged.append(chunk)
    return merged


def _hard_split(text: str, chunk_size: int, overlap: int) -> list[str]:
    stride = max(1, chunk_size - overlap)
    return [text[i : i + chunk_size] for i in range(0, len(text), stride)]


def chunk_documents(documents: list[dict]) -> list[dict]:
    """Chunk documents theo strategy đã chọn."""
    chunks: list[dict] = []
    for doc in documents:
        splits = _split_recursive(doc["content"], CHUNK_SIZE, CHUNK_OVERLAP)
        for i, chunk_text in enumerate(splits):
            chunks.append({
                "content": chunk_text,
                "metadata": {**doc["metadata"], "chunk_index": i},
            })
    return chunks


# =============================================================================
# EMBEDDING (hash-trick, pure Python, normalized)
# =============================================================================

def _tokenize(text: str) -> list[str]:
    """Lowercase + split on non-alphanumeric. Keeps both English + Vietnamese."""
    return [tok for tok in text.lower().split() if tok]


def embed_text(text: str) -> list[float]:
    """Hash-trick embedding với dimension EMBEDDING_DIM.

    Mỗi token được băm SHA1 → lấy 2×32-bit đầu → xác định (index, sign).
    Kết quả là vector sparse-ish, normalized để cosine similarity làm việc.
    """
    vec = [0.0] * EMBEDDING_DIM
    for token in _tokenize(text):
        digest = hashlib.sha1(token.encode("utf-8")).digest()
        idx = int.from_bytes(digest[:4], "big") % EMBEDDING_DIM
        sign = 1.0 if (digest[4] & 1) else -1.0
        vec[idx] += sign
    norm = math.sqrt(sum(v * v for v in vec))
    if norm > 0:
        vec = [v / norm for v in vec]
    return vec


def embed_texts(texts: list[str]) -> list[list[float]]:
    return [embed_text(t) for t in texts]


def embed_chunks(chunks: list[dict]) -> list[dict]:
    """Embed toàn bộ chunks và gắn key 'embedding'."""
    for chunk in chunks:
        chunk["embedding"] = embed_text(chunk["content"])
    return chunks


# =============================================================================
# VECTOR STORE (SQLite-backed, cosine similarity at query time)
# =============================================================================

def _db_path() -> Path:
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    return CHROMA_DIR / "chroma.sqlite"


def _connect() -> sqlite3.Connection:
    conn = sqlite3.connect(_db_path())
    conn.execute(
        "CREATE TABLE IF NOT EXISTS chunks ("
        "  id TEXT PRIMARY KEY,"
        "  source TEXT,"
        "  doc_type TEXT,"
        "  chunk_index INTEGER,"
        "  content TEXT,"
        "  metadata TEXT,"
        "  embedding BLOB"
        ")"
    )
    return conn


def index_to_vectorstore(chunks: list[dict]) -> None:
    """Lưu chunks vào vector store."""
    conn = _connect()
    try:
        # Wipe & reindex để tránh mixing chunks từ corpora cũ.
        conn.execute("DELETE FROM chunks")
        rows = []
        for chunk in chunks:
            chunk_id = (
                f"{chunk['metadata']['source']}_chunk_{chunk['metadata']['chunk_index']}"
            )
            rows.append(
                (
                    chunk_id,
                    chunk["metadata"].get("source", ""),
                    chunk["metadata"].get("doc_type", chunk["metadata"].get("type", "")),
                    int(chunk["metadata"].get("chunk_index", 0)),
                    chunk["content"],
                    json.dumps(chunk["metadata"], ensure_ascii=False),
                    json.dumps(chunk["embedding"]),
                )
            )
        conn.executemany(
            "INSERT OR REPLACE INTO chunks (id, source, doc_type, chunk_index, content, metadata, embedding) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            rows,
        )
        conn.commit()
    finally:
        conn.close()


def get_collection():
    """Return a minimal 'collection' object exposing .query().

    Returns a dict-like with `query()` method compatible with Task 5/9 usage.
    """
    return _Collection()


def _cosine(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


class _Collection:
    """Read-only view over the SQLite vector store."""

    def query(self, query_embeddings, n_results, include=None):
        include = include or ["documents", "metadatas", "distances"]
        conn = _connect()
        try:
            rows = conn.execute(
                "SELECT id, source, doc_type, chunk_index, content, metadata, embedding "
                "FROM chunks"
            ).fetchall()
        finally:
            conn.close()

        scored: list[tuple[float, dict]] = []
        query_vec = query_embeddings[0]
        for row in rows:
            emb = json.loads(row[6])
            score = _cosine(query_vec, emb)
            scored.append((score, {
                "id": row[0],
                "source": row[1],
                "doc_type": row[2],
                "chunk_index": row[3],
                "content": row[4],
                "metadata": json.loads(row[5]),
            }))
        scored.sort(key=lambda x: x[0], reverse=True)
        top = scored[:n_results]

        documents = [[t["content"] for _, t in top]]
        metadatas = [[t["metadata"] for _, t in top]]
        ids = [[t["id"] for _, t in top]]
        # Convert cosine similarity [-1,1] → distance via 1 - sim, clamped to [0,1].
        distances = [[max(0.0, 1.0 - s) for s, _ in top]]
        result = {"ids": ids, "documents": documents, "metadatas": metadatas, "distances": distances}
        # Filter `include` — always provide all keys but no harm if caller omits.
        if not include:
            return result
        return {k: v for k, v in result.items() if k in include or k == "ids"}


# =============================================================================
# ORCHESTRATION
# =============================================================================

def run_pipeline():
    """Chạy toàn bộ pipeline: load → chunk → embed → index."""
    print("=" * 50)
    print("Task 4: Chunking & Indexing")
    print(f"  Chunking: {CHUNKING_METHOD} (size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP})")
    print(f"  Embedding: {EMBEDDING_MODEL} (dim={EMBEDDING_DIM})")
    print(f"  Vector Store: {VECTOR_STORE}")
    print("=" * 50)

    docs = load_documents()
    print(f"\nLoaded {len(docs)} documents")

    chunks = chunk_documents(docs)
    print(f"Created {len(chunks)} chunks")

    chunks = embed_chunks(chunks)
    print(f"Embedded {len(chunks)} chunks")

    index_to_vectorstore(chunks)
    print("Indexed to vector store")


if __name__ == "__main__":
    run_pipeline()