#!/usr/bin/env python3
"""The Comment Above the Code — make.fun bounty entry.

Writes a single line, at most 200 characters, as if it were the comment a
developer left above fragile production code: the kind of line that is funny
because it is true.

Run: python3 main.py
Writes: output/entry.txt (and /output/entry.txt when that directory exists,
which is where the grader reads it).
"""

import os

ENTRY = "// This only works because a race condition has been winning since 2019. Do not make it fair."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters, must be 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    here = os.path.dirname(os.path.abspath(__file__))
    targets = []
    if os.path.isdir("/output"):
        targets.append("/output/entry.txt")
    local = os.path.join(here, "output")
    os.makedirs(local, exist_ok=True)
    targets.append(os.path.join(local, "entry.txt"))
    for path in targets:
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to {', '.join(targets)}")
    print(ENTRY)


if __name__ == "__main__":
    main()
