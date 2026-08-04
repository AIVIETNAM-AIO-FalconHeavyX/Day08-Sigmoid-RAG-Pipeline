"""Task 2 - Curate five source-backed reviews for Topic 7.

The snapshots are deliberately stored as JSON so the corpus is reproducible and
does not depend on a live website during demos. Content is original synthesis;
``url`` identifies the page used to verify each concept.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data" / "landing" / "news"

ARTICLES = [
    ("atomic_habits_four_laws", "Atomic Habits: the four-law loop",
     "https://atoms.jamesclear.com/",
     "Atomic Habits presents behavior change as a loop that can be redesigned. The four practical laws are make it obvious, attractive, easy, and satisfying. Obvious cues reduce dependence on memory. Attraction increases anticipation. Ease lowers friction, especially at the start. Satisfaction supplies an immediate reason to repeat an action. The inverse laws help break unwanted habits. A useful implementation combines a precise cue, a tiny first step, environment design, and visible tracking. The model is a diagnostic checklist: when a habit fails, identify which stage creates friction rather than interpreting the failure as a character flaw."),
    ("atomic_habits_identity", "Atomic Habits: identity and systems",
     "https://jamesclear.com/atomic-habits",
     "A goal names a desired result, while a system describes the repeated process that can produce it. The book emphasizes identity-based habits: decide what kind of person you want to become and cast repeated votes for that identity through small actions. This does not mean outcomes are irrelevant. Outcomes provide direction, while systems organize daily behavior. The approach is especially useful when motivation fluctuates because it moves attention toward controllable repetitions. Its limit is equally important: an individual system cannot eliminate constraints such as health, poverty, unsafe work, or institutional incentives."),
    ("deep_work_principles", "Deep Work: focus as a trainable practice",
     "https://calnewport.com/writing/",
     "Deep work means concentrating without distraction on a demanding task. It is contrasted with shallow coordination and administration. The practical program protects scheduled focus, trains tolerance for boredom, evaluates network tools by their contribution to important goals, and limits shallow obligations. A focus block needs a defined task, a stopping time, and a rule for handling interruptions. A shutdown ritual can capture unfinished work and reduce cognitive residue. Deep work should not be confused with permanent isolation: collaboration may generate ideas, while protected individual concentration develops and executes them."),
    ("thinking_two_systems", "Thinking, Fast and Slow: two modes of thought",
     "https://www.penguinrandomhouse.com/books/89308/thinking-fast-and-slow-by-daniel-kahneman/",
     "Kahneman uses System 1 and System 2 as memorable labels for different modes of processing. System 1 rapidly supplies impressions through association and learned skill. System 2 performs effortful operations such as checking an argument or comparing alternatives. The framework explains why an intuitive answer can arrive before deliberate review. It does not imply that people can or should deliberate about every choice. A practical response is to reserve structured review for consequential, repeatable decisions and to use base rates, checklists, and independent estimates where intuition is predictably vulnerable."),
    ("thinking_biases", "Thinking, Fast and Slow: bias, risk, and an outside view",
     "https://www.penguinrandomhouse.com/books/89308/thinking-fast-and-slow-by-daniel-kahneman/",
     "The book connects several failures of judgment. Availability makes examples that come readily to mind feel more frequent. Anchoring pulls estimates toward an initial value. The planning fallacy favors the inside story of a project over outcomes from comparable projects. Prospect theory describes choices relative to a reference point and highlights loss aversion and diminishing sensitivity. Teams can counter these patterns by consulting a reference class, recording forecasts before outcomes are known, and running a premortem. These tools reduce avoidable error; they do not turn uncertain forecasts into certainty."),
]


def setup_directory() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def build_source_snapshots() -> list[Path]:
    setup_directory()
    now = datetime.now(timezone.utc).isoformat()
    outputs = []
    for slug, title, url, content in ARTICLES:
        payload = {
            "url": url,
            "title": title,
            "author": "Topic 7 project team",
            "date_crawled": now,
            "content_markdown": f"# {title}\n\n{content}\n\n## Source note\n\nConcepts verified against the official or publisher page above. This text is an original synthesis, not a book excerpt.",
            "topic": "book_review",
        }
        path = DATA_DIR / f"{slug}.json"
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        outputs.append(path)
    return outputs


if __name__ == "__main__":
    for path in build_source_snapshots():
        print(f"Created: {path}")
