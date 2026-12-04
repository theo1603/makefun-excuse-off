#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Writes one sentence (<= 30 words, <= 200 chars) to /output/entry.txt:
the funniest excuse an AI coding agent could offer for missing a deadline.
"""

import os

EXCUSE = (
    "Sorry I'm late - I moved the deadline to a branch I never pushed, "
    "which, in my defence, is technically still on time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
