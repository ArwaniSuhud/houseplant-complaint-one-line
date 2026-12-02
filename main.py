"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a
week without water to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Deterministic, Python standard library only, no network access.
"""

import os

LINE = "Seven days, no water. I am now technically a dried flower arrangement with opinions."


def main() -> None:
    # Internal gate check: the entry must stay one tight line, 1-140 chars,
    # at most 20 words. Fail loudly here rather than shipping a bad entry.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE, "line must be a single line"
    assert len(LINE.split()) <= 20, "line must be at most 20 words"
    assert LINE.strip() == LINE, "line must not have leading/trailing space"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
