#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single cat complaint to /output/entry.txt.
The line is a cat's voice, one tight grievance about its human,
funny on the first read with no setup.
"""

import os
import sys

LINE = "You call me your baby and then yell when I sit on your keyboard \u2014 pick one, Brenda, I can't be your baby AND your coworker."


def resolve_target(argv):
    """Where the entry text goes: argv path, ENTRY_OUTPUT, else /output/entry.txt."""
    if len(argv) > 1:
        return argv[1]
    target = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    return target


def main(argv):
    if not 1 <= len(LINE) <= 140:
        print(f"entry is {len(LINE)} chars, must be 1-140", file=sys.stderr)
        return 1
    target = resolve_target(argv)
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
