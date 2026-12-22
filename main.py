#!/usr/bin/env python3
"""Write the one-sentence excuse to /output/entry.txt (gate: 1-240 chars)."""

import os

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
