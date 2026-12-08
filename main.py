"""One Bold Line: Crypto and AI Predictions for 2027 — entry program.

Writes one bold, specific, checkable prediction line to
/output/entry.txt. Gate: UTF-8 text, 1 to 200 characters.
"""

import os

LINE = (
    "By December 2027 the most profitable wallet on a top-three "
    "exchange will be an AI agent's, and a regulator will have "
    "forced one fund to admit no human approved its trades."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
