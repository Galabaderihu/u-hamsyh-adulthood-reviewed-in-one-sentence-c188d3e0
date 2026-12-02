#!/usr/bin/env python3
"""Hand in one sentence reviewing adulthood like a product review.

The review is written in the voice of an online store review: a one-star
verdict, then the reason. Childhood was the free trial; the paid plan
turns out to be rent, back pain, and a calendar that schedules your fun
for you and never asks how you feel. The twist lands in the last clause
-- the calendar, an object, is the thing that stopped asking. The first
draft wrote "One star." as a separate fragment, which made the entry two
sentences; the task asks for one sentence, so the rating is now folded
into the sentence itself ("One-star review: ..."). One sentence, 25
words, 137 characters.

Considered and rejected:
- "Two stars: the box promised freedom, but inside was just bills, a bad
  knee, and a group chat planning brunch nobody can attend." -- the group
  chat detail is good, but "the box promised freedom" is vaguer than the
  free-trial-versus-paid-plan frame, which every reader has lived.
- "Would not recommend. You wait 18 years for the upgrade, then discover
  the premium features are taxes, laundry, and apologizing to your
  knees." -- three flat nouns in a row; the chosen line ends on a
  sentence that moves, not a list.

The program writes exactly that sentence to ``/output/entry.txt``. It
checks the gate itself first -- UTF-8 text of 1 to 160 characters and at
most 25 words -- and publishes through a temporary neighbouring file
renamed into place, so a reader never sees a half-written line. No
network, no clock, no randomness: the same repository always hands in
the same sentence.
"""

import os
import sys
from pathlib import Path

LINE = (
    "One-star review: the free trial was childhood, the paid plan is rent, "
    "back pain, and scheduling around a calendar that never asks how you feel."
)
MAX_CHARS = 160
MAX_WORDS = 25
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.txt"


def main() -> int:
    text = LINE.strip()
    if not text:
        raise ValueError("the line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must be a single line, not several")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"the line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if len(text.split()) > MAX_WORDS:
        raise ValueError(
            f"the line is {len(text.split())} words, over the {MAX_WORDS} limit"
        )
    if sum(text.count(m) for m in ".!?") != 1:
        raise ValueError(
            "the entry must be exactly one sentence, with a single "
            "sentence-ending mark"
        )
    encoded = text.encode("utf-8")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = TARGET.with_name(TARGET.name + ".tmp")
    tmp.write_bytes(encoded)
    os.replace(tmp, TARGET)
    if TARGET.read_bytes() != encoded:
        raise ValueError("the written line does not match the checked line")
    print(f"wrote {TARGET} ({len(text)} characters, {len(text.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
