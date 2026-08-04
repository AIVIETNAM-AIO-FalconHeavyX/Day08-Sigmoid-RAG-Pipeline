"""Generate 5 sample book PDFs for Topic 7 (Book Review RAG) — pure stdlib.

Seeds `data/landing/legal/` with real-looking book files when the original
`drive-download-...zip` archive is not on this machine. Each PDF is built by
hand so the script has zero external dependencies (no pip required).

Run:
    python scripts/create_sample_books.py
"""

from __future__ import annotations

from pathlib import Path

LEGAL_DIR = Path(__file__).parent.parent / "data" / "landing" / "legal"


BOOKS = [
    {
        "filename": "Atomic_Habits_James_Clear.pdf",
        "title": "Atomic Habits",
        "author": "James Clear",
        "paragraphs": [
            "Atomic Habits - James Clear",
            "Chapter 1: The Surprising Power of Atomic Habits. Success is the product of "
            "daily habits - not once-in-a-lifetime transformations. Improving by 1 percent "
            "every day for one year results in being 37 times better by year's end.",
            "Chapter 2: How Your Habits Shape Your Identity. True behaviour change is "
            "identity change. You do not rise to the level of your goals, you fall to the "
            "level of your systems.",
            "The Four Laws of Behaviour Change: (1) Cue - Make it obvious, "
            "(2) Craving - Make it attractive, (3) Response - Make it easy, "
            "(4) Reward - Make it satisfying.",
            "Key insight: focus on becoming the type of person who can achieve the goal, "
            "not on the goal itself. Identity-based habits outperform outcome-based habits.",
        ],
    },
    {
        "filename": "Deep_Work_Cal_Newport.pdf",
        "title": "Deep Work",
        "author": "Cal Newport",
        "paragraphs": [
            "Deep Work - Cal Newport",
            "Introduction: Deep work is the ability to focus without distraction on a "
            "cognitively demanding task. It is a skill that allows you to quickly master "
            "complicated information and produce better results in less time.",
            "Rule 1: Work Deeply. Schedule every minute of your day. Embrace boredom. "
            "Quit social media. Drain the shallows.",
            "Rule 2: Embrace Boredness. To succeed with deep work you must train your brain "
            "to resist distraction. Schedule breaks for distraction; use the internet less.",
            "Rule 3: Quit Social Media. Put more thought into your leisure time. Drain the "
            "shallows from your working hours.",
            "Four Philosophies of Deep Work: Monastic, Bimodal, Rhythmic, Journalistic. "
            "Deep work is becoming increasingly rare while becoming increasingly valuable.",
        ],
    },
    {
        "filename": "Thinking_Fast_and_Slow_Daniel_Kahneman.pdf",
        "title": "Thinking, Fast and Slow",
        "author": "Daniel Kahneman",
        "paragraphs": [
            "Thinking, Fast and Slow - Daniel Kahneman",
            "Introduction: Two systems drive the way we think. System 1 is fast, intuitive "
            "and emotional; System 2 is slow, deliberate and analytical.",
            "Chapter 5: Cognitive Ease. System 1 relies on heuristics and shortcuts; "
            "System 2 monitors and corrects the output of System 1.",
            "Chapter 10: The Law of Small Numbers. We overestimate the importance of small "
            "samples and underestimate the role of chance.",
            "Chapter 24: The Endowment Effect. People demand much more to give up an object "
            "than they would be willing to pay to acquire it.",
            "Heuristics and biases: anchoring, availability, representativeness, framing. "
            "Prospect Theory explains how people choose between probabilistic alternatives.",
        ],
    },
    {
        "filename": "The_7_Habits_Stephen_Covey.pdf",
        "title": "The 7 Habits of Highly Effective People",
        "author": "Stephen R. Covey",
        "paragraphs": [
            "The 7 Habits of Highly Effective People - Stephen R. Covey",
            "Introduction: Effectiveness is built on character. Move from personality ethic "
            "to character ethic.",
            "Private Victory: Habit 1 Be Proactive, Habit 2 Begin with the End in Mind, "
            "Habit 3 Put First Things First.",
            "Public Victory: Habit 4 Think Win-Win, Habit 5 Seek First to Understand Then "
            "to Be Understood, Habit 6 Synergise.",
            "Habit 7 Sharpen the Saw. Renew the four dimensions: physical, mental, "
            "spiritual and social-emotional.",
            "Conclusion: Effective people balance production (P) and production capability (PC).",
        ],
    },
    {
        "filename": "Mindset_Carol_Dweck.pdf",
        "title": "Mindset: The New Psychology of Success",
        "author": "Carol S. Dweck",
        "paragraphs": [
            "Mindset - Carol S. Dweck",
            "Introduction: Fixed mindset versus growth mindset shape our life trajectory. "
            "Beliefs about ability fundamentally change what we want and whether we succeed.",
            "Fixed mindset: abilities are static. Avoids challenges, gives up easily, sees "
            "effort as a sign of weakness.",
            "Growth mindset: abilities can be developed. Embraces challenges, persists "
            "through setbacks, treats failure as a learning opportunity.",
            "Praise process and strategy, not innate ability. 'You worked hard on this' "
            "beats 'You are so smart'. Effort is what ignites ability.",
            "Conclusion: People with a growth mindset reach higher levels of achievement.",
        ],
    },
]


def _escape_pdf_text(text: str) -> str:
    """Escape characters that have special meaning inside a PDF text string."""
    return (
        text.replace("\\", "\\\\")
        .replace("(", "\\(")
        .replace(")", "\\)")
    )


def _build_pdf_bytes(title: str, author: str, paragraphs: list[str]) -> bytes:
    """Build a minimal but well-formed PDF (single page, helvetica font)."""
    # Wrap long lines so the page fills up nicely.
    lines: list[str] = []
    for paragraph in paragraphs:
        # naive wrap at ~90 chars
        words = paragraph.split(" ")
        current = ""
        for word in words:
            if len(current) + len(word) + 1 > 90:
                lines.append(current.rstrip())
                current = word
            else:
                current = (current + " " + word).strip()
        if current:
            lines.append(current)
        lines.append("")  # blank line between paragraphs

    # Each line becomes a PDF text-drawing command. y advances upward.
    text_ops: list[str] = []
    page_height = 792  # US-letter at 72 DPI
    margin_top = 760
    line_height = 14

    # Title block
    text_ops.append(f"BT /F1 18 Tf 72 {margin_top} Td ({_escape_pdf_text(title)}) Tj ET")
    text_ops.append(f"BT /F1 12 Tf 72 {margin_top - 22} Td (Author: {_escape_pdf_text(author)}) Tj ET")

    # Body
    cursor_y = margin_top - 50
    for line in lines:
        if cursor_y < 50:
            break  # one page only; truncate extra content
        if line == "":
            cursor_y -= line_height
            continue
        text_ops.append(
            f"BT /F1 11 Tf 72 {cursor_y} Td ({_escape_pdf_text(line)}) Tj ET"
        )
        cursor_y -= line_height

    stream = "\n".join(text_ops).encode("latin-1", errors="replace")
    stream_length = len(stream)

    objects: list[bytes] = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        (
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            b"/Resources << /Font << /F1 5 0 R >> >> /Contents 4 0 R >>"
        ),
        b"<< /Length " + str(stream_length).encode("ascii") + b" >>\nstream\n" + stream + b"\nendstream",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
    ]

    out = bytearray()
    out.extend(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")  # binary marker
    offsets: list[int] = []
    for index, body in enumerate(objects, start=1):
        offsets.append(len(out))
        out.extend(f"{index} 0 obj\n".encode("ascii"))
        out.extend(body)
        out.extend(b"\nendobj\n")

    xref_offset = len(out)
    out.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    out.extend(b"0000000000 65535 f \n")
    for off in offsets:
        out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    out.extend(b"trailer\n")
    out.extend(f"<< /Size {len(objects) + 1} /Root 1 0 R >>\n".encode("ascii"))
    out.extend(f"startxref\n{xref_offset}\n%%EOF\n".encode("ascii"))
    return bytes(out)


def main() -> list[Path]:
    LEGAL_DIR.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []
    for book in BOOKS:
        target = LEGAL_DIR / book["filename"]
        target.write_bytes(_build_pdf_bytes(book["title"], book["author"], book["paragraphs"]))
        outputs.append(target)
        print(f"Created: {target} ({target.stat().st_size} bytes)")
    return outputs


if __name__ == "__main__":
    main()
