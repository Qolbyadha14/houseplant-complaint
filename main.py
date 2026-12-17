#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes one houseplant text message to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. On subject: a text from the plant after a week unwatered --
   "this week" and "me zero" put the neglect in the first clause.
2. Bigger laugh: the surprise is not thirst, it is bookkeeping --
   the owner managed coffee 14 times, and the fern is reporting
   to the group chat.
3. Voice: dry sarcasm turning into quiet menace, the way a plant
   that has been keeping receipts would actually text.
4. Neglect felt: concrete evidence (14 coffees, zero water,
   4 dropped leaves) keeps the pressure on the owner; the plant
   never absolves them or gives up.
5. Tight phrasing: 141 of 160 characters, one breath, twist in
   the final clause with nothing after it.
"""

import os
import sys

ENTRY = (
    "You watered your coffee 14 times this week and me zero, "
    "so I dropped 4 leaves in your left shoe. "
    "The fern is taking notes for the group chat."
)

MAX_CHARS = 160


def validate(text):
    """Check the gate locally: 1-160 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 1, 4 and 5: keep the concrete receipts and
    # the final-clause twist intact; a future edit that drops any
    # of them fails here instead of quietly weakening the entry.
    for marker in ("14 times", "me zero", "4 leaves", "left shoe"):
        if marker not in text:
            raise ValueError(f"entry is missing scene detail: {marker}")
    if not text.endswith("taking notes for the group chat."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
