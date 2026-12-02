#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes one line, the excuse an alarm clock gives its owner for failing
to wake them up, to /output/entry.txt. The line is at most 100 characters,
a single line, spoken by the clock itself.
"""

import os

# The excuse. First-person, clock with a personality: it did ring, the
# owner battered the snooze button, and now the clock is filing paperwork.
EXCUSE = "I rang. You hit snooze so hard I filed for workers' comp."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 100, f"entry must be 1-100 chars, got {len(text)}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Local-grade confirmation: the gate checks 1-100 chars, single line.
    print(f"wrote /output/entry.txt ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
