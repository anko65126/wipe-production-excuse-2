#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Builds one excuse line, at most 140 characters, and writes it to
/output/entry.txt. The line is fixed text assembled from three clauses;
running the program twice produces byte-identical output, and it needs
no network, no input files and no randomness.
"""

import os

FIRST = "The command was for staging, but the terminal was on production."
SECOND = "The backup is from March and staging is untouched,"
THIRD = "which changes nothing."

LIMIT = 140


def build_line() -> str:
    line = " ".join((FIRST, SECOND, THIRD))
    if len(line) > LIMIT:
        raise ValueError("entry exceeds the 140-character limit")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(build_line())


if __name__ == "__main__":
    main()
