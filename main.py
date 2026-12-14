#!/usr/bin/env python3
"""Write one single-sentence excuse for being late to /output/entry.txt.

The joke is a small security failure at home: the keys were put
somewhere safe last night, and this morning their owner turned out
not to be cleared to know where that was. It is an excuse a person
could actually say out loud, and the twist is in the clearance list,
not in traffic, weather, or a pet.
"""

import os
import sys

LINE = (
    "Sorry I'm late — last night I hid my keys somewhere safe, "
    "and this morning I wasn't on the list of people allowed to know where."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate is 1 to 160")
    if line != line.strip() or "\n" in line:
        raise ValueError("line must be a single line with no stray whitespace")
    if sum(line.count(mark) for mark in ".!?") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")


def main() -> int:
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(out, "rb") as fh:
        written = fh.read()
    if written != (LINE + "\n").encode("utf-8"):
        raise RuntimeError("read-back does not match the line that was written")
    print(LINE)
    print(f"({len(LINE)} characters, written to {out})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
