"""Quantum One-Liner Sprint entry.

Writes exactly one funny line about Schrodinger's cat to
/output/entry.txt. Deterministic, standard library only, no network,
no randomness: the same line every run.
"""

import os

LINE = (
    "Schrödinger's cat finally opened its own box, looked at the "
    "physicist, and said: 'Relax — I've been dead for years. "
    "You're the one who's still trapped in here.'"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"line is {len(text)} characters, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
