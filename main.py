#!/usr/bin/env python3
"""One Line, One Whole Story — entry program.

Writes a single one-line tiny story to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line (227 characters, one sentence, gate 1-240):
A lighthouse keeper has lit his lamp every night for thirty years for a
ship that never came. The turn: the night he finally lets it go dark,
a passing freighter's beam finds his window instead — and he waves,
for the first time, at someone who waves back. The ending re-lights
the opening: thirty years of one-way signalling become a first
two-way connection. Character, turn, ending, economy, voice.
"""

import os
import sys

LINE = (
    "For thirty years the lighthouse keeper lit the lamp for a ship "
    "that never came, and the night he finally let it go dark, a "
    "passing freighter's beam found his window \u2014 and he waved, "
    "for the first time, at someone who waved back."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    if not 1 <= len(LINE) <= 240:
        raise ValueError(f"line is {len(LINE)} chars, outside the 1-240 gate")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
