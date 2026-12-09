"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes the single entry sentence to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os
import re

ENTRY = (
    "Crack one egg into the last 60 seconds, add a spoon of peanut butter "
    "and chilli crisp — 3-cent noodles, 5-star bowl."
)

MAX_CHARS = 180


def validate(entry: str) -> None:
    """The entry must be exactly one sentence of at most 180 characters."""
    if not entry or entry != entry.strip():
        raise ValueError("Entry must not be empty or have surrounding whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"Entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    # Exactly one sentence terminator, and it must end the sentence.
    if len(re.findall(r"[.!?]", entry)) != 1 or not entry.endswith("."):
        raise ValueError("Entry must be exactly one sentence")


def main() -> None:
    # Honoured for parity with the make.fun runner contract; this entry
    # needs no input files, but the directory is read if present.
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    if os.path.isdir(input_dir):
        print(f"Input dir: {input_dir} (no input files needed)")

    validate(ENTRY)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)}-character entry to {path}")


if __name__ == "__main__":
    main()
