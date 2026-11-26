#!/usr/bin/env python3
"""One-Sentence Absurd Invention Pitch entry.

Writes one original sentence pitching a ridiculous invention that fixes a
tiny everyday annoyance -- a washing machine that negotiates over hostage
socks -- to entry.txt in the output directory. Deterministic: the same
sentence, byte for byte, on every run. No network, no dependencies.
"""

import os

ENTRY = "A washing machine that returns one sock per cycle as a hostage negotiation, demanding premium fabric softener before it releases the other."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
