#!/usr/bin/env python3
"""One reusable cold-email subject-line formula + one filled example.

Gate: /output/entry.txt, UTF-8, 1-280 characters; brief: under 40 words
total. Writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic, stdlib only.
"""
import os

FORMULA = "Formula: [Name], [specific result] for [company] without [pain]?"
EXAMPLE = "Example: Maya, 11 extra demos for Acme without another SDR?"
ENTRY = FORMULA + "\n" + EXAMPLE + "\n"


def main():
    words = ENTRY.split()
    assert len(words) < 40, f"too many words: {len(words)}"
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 280, f"bad length: {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY
    print(f"wrote {path}: {len(words)} words, {len(ENTRY)} chars, "
          f"{len(data)} bytes")
    print(back, end="")


if __name__ == "__main__":
    main()
