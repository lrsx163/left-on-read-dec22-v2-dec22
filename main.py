#!/usr/bin/env python3
"""Write the one-sentence excuse to /output/entry.txt (gate: 1-240 chars)."""

import os

# Gate check: 114 characters, inside the 1-240 limit, no trailing newline.
ENTRY = (
    "Sorry, I drafted a perfect reply in my Notes app, admired it for "
    "two days, and somehow counted that as sending it."
)

# Enforce the bounty gate at runtime: the entry must be 1-240 characters,
# so fail before writing anything if a future edit breaks the limit.
assert 1 <= len(ENTRY) <= 240, f"ENTRY is {len(ENTRY)} chars, gate is 1-240"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
