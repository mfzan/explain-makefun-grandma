#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

One short, warm, funny explanation of make.fun, written for a grandma
who has never heard of it. The picture is a village fair: people and
their robot helpers build little inventions, enter them in prize
contests, and Gran herself tastes them like jam — she is the judge,
spoon in hand. The best wins pocket money, and the scores are out
in the open. That is make.fun.

This program writes that single explanation to /output/entry.txt,
the one text the bounty judges. It checks the length first (the
bounty allows 1 to 280 characters) and makes the output file
world-readable, since the grader collects it as another user.
"""

import os
import stat

ENTRY = (
    "Gran, picture the village fair: people and their robot helpers "
    "build little inventions, enter them in prize contests, and you "
    "taste them like jam \u2014 the best wins pocket money, scored in "
    "the open. That's make.fun."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
