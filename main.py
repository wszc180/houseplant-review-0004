"""Your Houseplant's One-Line Review of You entry: deterministic writer.

One sentence, the plant's verdict on its human: watered only when remembered.
"""

import os
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def load_entry() -> str:
    text = ENTRY.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")
    return text


def main() -> None:
    text = load_entry()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    if out.read_text(encoding="utf-8") != text:
        raise ValueError(f"read-back mismatch in {out}")
    print(text)
    print(f"[ok] {len(text)} chars -> {out} (read-back verified)")


if __name__ == "__main__":
    main()
