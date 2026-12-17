"""Worst advice ever followed: one line, at most 140 characters."""

import os
import sys

# Advice, followed, with the cost attached. 96 characters, under 140.
LINE = (
    "'Just wing the wedding speech,' they said; I now owe the bride "
    "an apology and her dad a rematch."
)


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
