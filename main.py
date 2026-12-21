#!/usr/bin/env python3
"""Text From Dad -- a single, perfect dad text.

The gag: every dad text opens with the mild alarm of "call me when you
can," which normally means something is wrong. This one immediately
defuses it -- nothing is wrong -- and then lands on a proudly trivial
reason: he found the good flashlight (the one that was lost for years,
the one nobody was allowed to touch) and wants witnesses to the
triumph. Urgency, reassurance, and a tiny domestic victory, all in
one breath. That is the whole dad-text genre in a single line.

The program is deterministic and dependency-free: it validates the
entry text, then writes it as exactly one line (with no trailing
newline) to /output/entry.txt.
"""

import os

ENTRY = "Call me when you can. Nothing's wrong, I just found the good flashlight and want witnesses."
OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 160
# Every character Python's str.splitlines() treats as a line boundary.
LINE_BREAKS = frozenset("\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029")


def validate(text: str) -> str:
    """Check that *text* is a valid single-line entry and return it.

    Raises ValueError if the text is empty, longer than 160
    characters, or spans more than one line.
    """
    if not text or not text.strip():
        raise ValueError("entry must be non-empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry must be at most {MAX_LENGTH} characters, got {len(text)}"
        )
    # Reject every line-boundary character explicitly (splitlines alone
    # would silently accept a trailing newline as still "one line").
    if not LINE_BREAKS.isdisjoint(text):
        raise ValueError("entry must be exactly one line")
    return text


def main() -> None:
    """Validate the entry and write it to OUTPUT_PATH."""
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
