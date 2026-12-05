#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line -- the pettiest thing a piece of software ever did
to a person -- to /output/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = "My microwave beeped once, waited until I sat back down, then beeped four more times."


def main() -> None:
    if not LINE.strip():
        raise SystemExit("entry line must not be empty")
    if len(LINE) > 140:
        raise SystemExit(f"entry line is {len(LINE)} chars, over the 140-char cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
