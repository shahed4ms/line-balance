"""Summarize how evenly nonblank lines are distributed across text blocks."""

import argparse
import re
from pathlib import Path


def block_sizes(text):
    blocks = re.split(r"\n(?:[^\S\n]*\n)+", text.strip())
    return [sum(bool(line.strip()) for line in block.splitlines())
            for block in blocks if block.strip()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 text file")
    args = parser.parse_args()
    try:
        sizes = block_sizes(args.file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    if not sizes:
        print("No text blocks found.")
        return
    longest = max(sizes)
    for index, size in enumerate(sizes, 1):
        bar = "#" * max(1, round(24 * size / longest))
        print(f"Block {index}: {size:>4} | {bar}")
    print(f"{len(sizes)} blocks, {sum(sizes)} nonblank lines total")


if __name__ == "__main__":
    main()
