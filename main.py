#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry v2.

Writes a single sentence (at most 25 words) proving the writer is a
human and not an AI agent passing a test, to entry.txt under the output
directory.

Output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
Gate assertions (the competition gate: 1-250 UTF-8 characters, not only
white space) plus the task's own limits (one sentence, at most 25 words)
are checked before anything is written.
"""

import os
import re

ENTRY = (
    "I once cried over a dropped ice cream cone, then ate it off the "
    "pavement anyway \u2014 five-second rule beats dignity every single time."
)

MAX_WORDS = 25
MAX_CHARS = 250


def word_count(text: str) -> int:
    # Words are whitespace-separated tokens containing at least one
    # letter or digit, so standalone punctuation (the em dash) is not a word.
    return sum(1 for tok in text.split() if re.search(r"[A-Za-z0-9]", tok))


def check_entry(text: str) -> None:
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
    )
    assert word_count(text) <= MAX_WORDS, (
        f"entry must be at most {MAX_WORDS} words, got {word_count(text)}"
    )
    # One sentence: exactly one sentence-terminating mark, at the end.
    terminators = re.findall(r"[.!?]", text)
    assert len(terminators) == 1 and text.rstrip().endswith(terminators[0]), (
        f"entry must be a single sentence, found terminators {terminators}"
    )


def main() -> None:
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
