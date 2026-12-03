#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about the internet to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only, no network, no randomness, no timestamps.
"""

import os

ENTRY = "Nobody reads the article; they just argue about the headline."


def main():
    # The gate requires 1-200 characters and exactly one sentence:
    # one terminal period, no other sentence-ending punctuation.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    assert ENTRY.strip() == ENTRY, "entry must not have surrounding whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # exactly the sentence, no trailing newline


if __name__ == "__main__":
    main()
