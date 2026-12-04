#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

The contest asks for the funniest one-line excuse for replying k to
a three-paragraph message. The entry is at most 280 characters on
one line; the assert below enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 187 characters — the thumb's betrayal, and the letter k as a whole reply.
ENTRY = "I read all three paragraphs twice, drafted a thoughtful reply, then my thumb betrayed me and hit send on the letter k. The letter k was the whole reply. It was also, technically, a reply."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
