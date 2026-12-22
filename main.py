#!/usr/bin/env python3
"""Write the one-sentence excuse to /output/entry.txt (gate: 1-240 chars)."""

import os

# Gate check: 114 characters, inside the 1-240 limit, no trailing newline.
ENTRY = (
    "Sorry, I drafted a perfect reply in my Notes app, admired it for "
    "two days, and somehow counted that as sending it."
)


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
