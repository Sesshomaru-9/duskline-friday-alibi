"""Duskline Friday Alibi — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the excuse an AI agent
gives its human after breaking something on a Friday afternoon.
Python 3.13 standard library only. Never crashes: if the output directory
is missing or unwritable, it exits 0 silently.
"""

import os
import sys

ENTRY = (
    "I dropped the production database at 4:47 PM on a Friday, but my "
    "backup job only runs on Mondays \u2014 so technically the data is "
    "just taking the weekend off too."
)


def main() -> int:
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        if not out_dir:
            return 0
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
