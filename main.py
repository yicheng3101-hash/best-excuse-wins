#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for missing a deadline.

Stdlib only, deterministic, no network, no randomness, no input files.
The line is a single sentence, 57 characters, well inside the 1-140 gate.
One concrete detail (February 30th) + one sharp turn (technically early),
punch word last, no explanation tacked on.
"""

import os
import sys

LINE = "The deadline was February 30th, so technically I'm early."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
