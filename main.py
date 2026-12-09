#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line: make.fun entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""
import os

ENTRY = "refactor: one typo, 214 files, please don't check the diff"

# Gate (competition.yaml): entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space. Assert before writing so a bad
# revision fails loudly here instead of at the grader.
assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), "entry fails the gate"

def write_entry(text):
    """Write text to $MAKEFUN_OUTPUT_DIR/entry.txt, mode 0644."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path

def main():
    print(write_entry(ENTRY))

if __name__ == "__main__":
    main()
