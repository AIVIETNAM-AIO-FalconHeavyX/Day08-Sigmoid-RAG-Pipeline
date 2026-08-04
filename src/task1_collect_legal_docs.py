"""Task 1 - Build the Topic 7 book-review source pack.

The generated PDFs are original study notes (not copies of the books). Each note
records the primary/official page used to verify bibliographic and framework facts.
"""

from pathlib import Path

from fpdf import FPDF

DATA_DIR = Path(__file__).parent.parent / "data" / "landing" / "legal"

BOOK_GUIDES = [
    {
        "filename": "atomic_habits_reader_guide.pdf",
        "title": "Atomic Habits - Reader Guide",
        "author": "James Clear",
        "year": "2018",
        "source": "https://jamesclear.com/atomic-habits",
        "sections": [
            ("Core thesis", "Durable improvement comes from repeated small behaviors and from designing systems, not merely setting outcome goals. Habits also reinforce identity: repeated actions provide evidence for the kind of person one is becoming."),
            ("Four laws", "The practical framework is: make the cue obvious, make the behavior attractive, make the response easy, and make the reward satisfying. To weaken an unwanted habit, invert those principles: make it invisible, unattractive, difficult, and unsatisfying."),
            ("Application", "Specify a time and place for a behavior, attach it to an established routine, reduce the first action to a very small step, and track completion. Environment design often works better than relying on willpower."),
            ("Critical perspective", "The framework is strongest for repeated individual behaviors. It does not by itself remove structural constraints, clinical conditions, or conflicting incentives. Readers should treat it as a design toolkit rather than a guarantee."),
        ],
    },
    {
        "filename": "deep_work_reader_guide.pdf",
        "title": "Deep Work - Reader Guide",
        "author": "Cal Newport",
        "year": "2016",
        "source": "https://calnewport.com/writing/",
        "sections": [
            ("Core thesis", "Deep work is sustained, distraction-free concentration on cognitively demanding tasks. It supports learning difficult skills and producing high-value output, while shallow work is logistical and easy to replicate."),
            ("Four rules", "The book organizes its advice around working deeply, embracing boredom, quitting or tightly controlling social media, and draining shallow work. Time blocking and a shutdown ritual turn those ideas into operating routines."),
            ("Application", "Choose a depth philosophy that fits the job, protect focus blocks on the calendar, define a measurable target for each block, and batch communication. Evaluate tools by whether their major benefits support the few activities that matter most."),
            ("Critical perspective", "Access to uninterrupted time varies by occupation and caregiving duties. Collaboration and responsiveness can also create value. The useful question is therefore how much depth a role permits and which shallow obligations can be redesigned."),
        ],
    },
    {
        "filename": "thinking_fast_and_slow_reader_guide.pdf",
        "title": "Thinking, Fast and Slow - Reader Guide",
        "author": "Daniel Kahneman",
        "year": "2011",
        "source": "https://www.penguinrandomhouse.com/books/89308/thinking-fast-and-slow-by-daniel-kahneman/",
        "sections": [
            ("Two-system model", "System 1 is a label for fast, automatic, associative processing. System 2 is a label for slower, effortful, deliberate processing. They are explanatory characters, not literal anatomical regions."),
            ("Judgment and bias", "Intuition efficiently generates impressions but can substitute an easier question for a difficult one. Anchoring, availability, and overconfidence show why a coherent story can feel more certain than the evidence warrants."),
            ("Choice under risk", "The book explains prospect theory: outcomes are evaluated relative to a reference point, sensitivity diminishes as gains or losses grow, and losses often carry more psychological weight than comparable gains."),
            ("Application and limits", "Use checklists, base rates, outside views, and decision records where errors repeat. Slow thinking is costly and cannot monitor everything. Some findings discussed in popular behavioral science require attention to later replication evidence."),
        ],
    },
]


def _latin(text: str) -> str:
    """Built-in PDF fonts are Latin-1; retain readable punctuation."""
    return text.replace("–", "-").replace("’", "'").encode("latin-1", "replace").decode("latin-1")


def setup_directory() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def create_reader_guides() -> list[Path]:
    setup_directory()
    outputs = []
    for guide in BOOK_GUIDES:
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()
        pdf.set_title(guide["title"])
        pdf.set_author("Topic 7 RAG project - original study notes")
        pdf.set_font("Helvetica", "B", 18)
        pdf.multi_cell(0, 10, _latin(guide["title"]))
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Helvetica", size=11)
        pdf.multi_cell(0, 7, _latin(f"Author: {guide['author']} | Publication year: {guide['year']}"))
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(0, 7, _latin(f"Verification source: {guide['source']}"))
        pdf.ln(3)
        for heading, body in guide["sections"]:
            pdf.set_font("Helvetica", "B", 13)
            pdf.set_x(pdf.l_margin)
            pdf.multi_cell(0, 8, _latin(heading))
            pdf.set_font("Helvetica", size=11)
            pdf.set_x(pdf.l_margin)
            pdf.multi_cell(0, 7, _latin(body))
            pdf.ln(2)
        pdf.set_font("Helvetica", "I", 9)
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(0, 6, "Scope: This is an original educational summary. It contains no extended excerpts from the book.")
        output = DATA_DIR / guide["filename"]
        pdf.output(str(output))
        outputs.append(output)
    return outputs


if __name__ == "__main__":
    for path in create_reader_guides():
        print(f"Created: {path}")
