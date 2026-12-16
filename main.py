#!/usr/bin/env python3
"""Write one funny line: the excuse the bed gave for not letting you get up."""
import os
import sys

LINE = (
    "The pillow and I took a vote \u2014 two against one, you stay. "
    "Gravity's holding the blanket hostage until Monday apologises."
)


def main():
    out_path = None
    if len(sys.argv) > 2:
        out_path = os.path.join(sys.argv[2], "entry.txt")
    elif os.environ.get("OUTPUT_PATH"):
        out_path = os.environ["OUTPUT_PATH"]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    if not out_path:
        out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
