#!/usr/bin/env python3
"""Entry program for The Excuse You Blurt Out After Wiping Production.

Writes one line, 140 characters or fewer, to /output/entry.txt: the excuse
a developer blurts out in the first second after the production database
is gone. No network, no randomness, same bytes on every run.
"""

from pathlib import Path

EXCUSE_PARTS = [
    "The command was meant for staging.",
    "The terminal was on production, which is a UI problem,",
    "and the backup is from March. Blame the process.",
]

LINE = " ".join(EXCUSE_PARTS)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
