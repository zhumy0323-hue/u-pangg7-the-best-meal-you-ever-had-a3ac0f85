#!/usr/bin/env python3
"""Write one sentence about the best meal I ever had.

Writes the entry to /output/entry.txt as UTF-8, a single line with no
trailing newline. Standard library only, no network, no randomness:
two runs produce byte-identical output.
"""

import os

ENTRY = (
    "My grandmother's tomato-and-egg noodles on a rainy night, eaten "
    "standing in her kitchen as every chair was buried under "
    "laundry, steam fogging my glasses, and I have never wanted a meal "
    "back so badly."
)


def main() -> None:
    # One sentence, one line, no leading/trailing whitespace, <= 200 chars.
    assert isinstance(ENTRY, str) and ENTRY
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert len(ENTRY) <= 200, f"entry too long: {len(ENTRY)} chars"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
