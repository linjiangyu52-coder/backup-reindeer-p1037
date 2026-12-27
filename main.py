"""Write the one-line entry naming Santa's backup reindeer.

The joke is the name itself: a reindeer who has spent nine
Christmases on silent, still one ring away from flying.
"""

import os

LINE = (
    "Meet Missed Call, Santa's backup reindeer \u2014 "
    "on silent for nine Christmases, one ring from flying."
)
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> None:
    """Fail loudly rather than ship a line the gate would reject."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")


def main() -> None:
    check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"{LINE}  [{len(LINE)} chars]")


if __name__ == "__main__":
    main()
