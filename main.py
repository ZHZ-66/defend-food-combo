"""Defend Your Weirdest Food Combo in One Line.

Writes one defense line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only, deterministic: the same
sentence on every run, no randomness, no input, no network.
"""

import os

ENTRY = (
    "Soy sauce on watermelon sounds like a dare, but the salt pulls "
    "the melon sweeter and the umami gives it a savory depth, so each "
    "cold bite tastes like summer with a secret."
)

# Gate: entry.txt must be 1-199 UTF-8 chars, non-whitespace.
assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry out of gate"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
