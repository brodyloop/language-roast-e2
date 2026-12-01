#!/usr/bin/env python3
"""One-Line Language Roast — entry 2.

Writes the roast line to /output/entry.txt and prints it.
"""

import os

ROAST = "Haskell's compiler proved my program correct, then refused to run it until I apologised to the type system in writing."

MAX_CHARS = 160


def validate(line: str) -> None:
    """The bounty allows a single line of at most 160 characters."""
    if not line:
        raise ValueError("roast line is empty — entry must be 1-160 characters")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"roast line is {len(line)} characters, over the {MAX_CHARS}-character limit"
        )


def main() -> None:
    validate(ROAST)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    print(ROAST)


if __name__ == "__main__":
    main()
