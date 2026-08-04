"""Demo server: HTTP backend serving a chat UI on top of the RAG pipeline.

Run:
    python -X utf8 -m scripts.demo_server
Open http://localhost:8000 in any browser.

Pure stdlib (no Flask/Streamlit). Backend wraps `generate_with_citation` from
Task 10 so the demo uses exactly the same retrieval + generation stack that
passes the test suite.
"""

from __future__ import annotations

import json
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.task10_generation import generate_with_citation  # noqa: E402

HOST = "127.0.0.1"
PORT = 8000
INDEX_HTML = PROJECT_ROOT / "scripts" / "demo_index.html"

SUGGESTED_QUERIES = [
    "Trình bày 4 định luật thay đổi hành vi trong Atomic Habits?",
    "Carol Dweck định nghĩa growth mindset như thế nào?",
    "Deep work theo Cal Newport là gì?",
    "Hệ thống 1 và Hệ thống 2 trong Thinking, Fast and Slow khác nhau thế nào?",
    "7 thói quen của Stephen Covey gồm những gì?",
    "Sách 'Machine Learning Yearning' tập trung vào vấn đề gì?",
    "Sách 'Big Data Analytics' đề cập những chủ đề nào?",
]


class Handler(BaseHTTPRequestHandler):
    """Static-file + JSON chat endpoint, all in one."""

    def log_message(self, format, *args):  # silence noisy stdout
        sys.stderr.write(f"[demo_server] {self.address_string()} {format % args}\n")

    def _send(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            html = INDEX_HTML.read_text(encoding="utf-8")
            self._send(200, html.encode("utf-8"), "text/html; charset=utf-8")
            return
        if path == "/api/suggestions":
            body = json.dumps({"suggestions": SUGGESTED_QUERIES}).encode("utf-8")
            self._send(200, body, "application/json; charset=utf-8")
            return
        self._send(404, b"Not found", "text/plain")

    def do_POST(self) -> None:
        path = self.path.split("?", 1)[0]
        if path != "/api/chat":
            self._send(404, b"Not found", "text/plain")
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length).decode("utf-8") if length else "{}"
            payload = json.loads(raw) if raw.strip() else {}
        except (ValueError, json.JSONDecodeError) as exc:
            self._send(400, json.dumps({"error": f"bad json: {exc}"}).encode("utf-8"),
                       "application/json; charset=utf-8")
            return

        query = (payload.get("query") or "").strip()
        top_k = int(payload.get("top_k") or 5)
        if not query:
            self._send(400, json.dumps({"error": "query is required"}).encode("utf-8"),
                       "application/json; charset=utf-8")
            return

        try:
            result = generate_with_citation(query, top_k=max(1, min(top_k, 10)))
            response = {
                "answer": result.get("answer", ""),
                "retrieval_source": result.get("retrieval_source", "hybrid"),
                "sources": [
                    {
                        "content": s.get("content", ""),
                        "score": float(s.get("score", 0.0)),
                        "source": s.get("metadata", {}).get("source", "unknown"),
                        "doc_type": s.get("metadata", {}).get("type", "unknown"),
                        "source_tag": s.get("source", "hybrid"),
                    }
                    for s in result.get("sources", [])
                ],
            }
            self._send(200, json.dumps(response, ensure_ascii=False).encode("utf-8"),
                       "application/json; charset=utf-8")
        except Exception as exc:  # noqa: BLE001
            self._send(500, json.dumps({"error": str(exc)}).encode("utf-8"),
                       "application/json; charset=utf-8")


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    url = f"http://{HOST}:{PORT}/"
    print(f"📚 Book Review RAG demo running at {url}")
    print("Press Ctrl+C to stop.")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()