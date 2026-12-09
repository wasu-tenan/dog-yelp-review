#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one fixed dog-written Yelp review to entry.txt.
Python 3.13, standard library only.
"""

import argparse
import os
import sys
from pathlib import Path

ENTRY = (
    "Milo, 0 stars: The Dyson V15 ate my tennis ball, my sock, "
    "and my dignity in 40 seconds. "
    "It hums now. I hum back. We are not friends."
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Path to write entry.txt (default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt)",
    )
    args = parser.parse_args()

    if args.output is not None:
        out_path = args.output
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        out_path = Path(out_dir) / "entry.txt"

    if not (1 <= len(ENTRY) <= 200):
        print(f"entry is {len(ENTRY)} chars, must be 1-200", file=sys.stderr)
        return 1

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
