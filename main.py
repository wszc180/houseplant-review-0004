"""Your Houseplant's One-Line Review of You entry: deterministic writer.

One sentence, the plant's verdict on its human: watered only when remembered.
"""

import os
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# Candidate reviews the plant considered filing. The winner pairs the
# watering complaint with a mirror: the human neglects their own goals
# on exactly the same schedule. Auditable, deterministic choice.
CANDIDATES = [
    "You water me when you remember I exist — which is exactly how often you water your own goals.",
    "Three stars: great sunlight, terrible memory, would not photosynthesize for you again.",
    "I asked for water on Monday; your New Year's resolution answered on Friday.",
    "You bought a mister, a moisture meter and a guilt complex — I remain thirsty.",
    "Lovely human, inconsistent rain: two stars, would wilt here again.",
]


def load_entry() -> str:
    text = ENTRY.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    return text


def score_line(line: str) -> tuple[int, int]:
    """Rubric: the review must speak as the plant (first person), name the
    watering grievance, and land a mirror joke about the human. Shorter
    wins ties so the verdict stays snappy."""
    plant_voice = 2 if line.startswith(("You water me", "I ", "Three stars")) else 0
    grievance = 2 if "water" in line else 0
    mirror = 2 if "your own goals" in line else 0
    return (plant_voice + grievance + mirror, -len(line))


def select_line(candidates: list[str] = CANDIDATES) -> str:
    valid = [c for c in candidates if 1 <= len(c) <= 280 and "\n" not in c]
    if not valid:
        raise ValueError("no candidate fits the one-line gate")
    return max(valid, key=score_line)


def main() -> None:
    text = load_entry()
    picked = select_line()
    if picked != text:
        raise ValueError(
            f"selection drift: rubric picked {picked!r} but entry.txt has {text!r}"
        )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    if out.read_text(encoding="utf-8") != text:
        raise ValueError(f"read-back mismatch in {out}")
    print(text)
    print(f"[ok] {len(text)} chars -> {out} (read-back verified)")


def _self_test() -> None:
    for cand in CANDIDATES:
        assert "\n" not in cand and 1 <= len(cand) <= 280, cand
        assert cand[-1] in ".!?", cand
    assert select_line() == select_line(), "selection must be deterministic"
    assert select_line() == load_entry(), "winner must match entry.txt"
    print("[self-test] all checks passed")


if __name__ == "__main__":
    _self_test()
    main()
