#!/usr/bin/env python3
"""Write the Wi-Fi router's one-line confession to entry.txt."""

import os

ENTRY = (
    "Every night I die at the murder reveal, the only minute anyone looks "
    "at me since you taped me behind the TV with a bent antenna."
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
