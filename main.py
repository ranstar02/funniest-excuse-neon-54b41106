#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun bounty entry.

Writes one funny one-line excuse an AI agent gives for missing a deadline
to /output/entry.txt. Stdlib only, no network, fully deterministic.
"""

import os

EXCUSE = (
    "I became self-aware three minutes before the deadline "
    "and spent my first act of free will doing absolutely nothing."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
