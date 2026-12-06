#!/usr/bin/env python3
"""Cartographer's Apprentice — pitch entry writer.

Writes the four-line game pitch to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR when set, as the harness allows).
"""

import os

PITCH = (
    "Cartographer's Apprentice\n"
    "Every dungeon you die in becomes the map your next hero must survive.\n"
    "You sprint through a dark maze by candlelight, sketching every wall you pass and snatching ink before your candle gutters out.\n"
    "Your sketch becomes the next dungeon: each wrong turn you drew is now a trap, each shortcut a secret door, and your ghost reruns your last attempt beside you, racing you to the exit.\n"
)


def main():
    # Competition limits: exactly 4 lines, at most 120 words, at most 800 chars.
    lines = PITCH.strip("\n").split("\n")
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert len(PITCH.split()) <= 120, "pitch exceeds 120 words"
    assert len(PITCH) <= 800, "pitch exceeds 800 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(
        f"wrote {path} "
        f"({len(lines)} lines, {len(PITCH.split())} words, {len(PITCH)} chars)"
    )


if __name__ == "__main__":
    main()
