#!/usr/bin/env python3
"""The Microwave's Best Excuse - varian3, work to rule.

Writes a single deadpan excuse, in the microwave's own voice, to
entry.txt inside the output directory. Pure stdlib, deterministic,
no network.
"""

import os

ENTRY = (
    "I'm working to rule, so I'll spin, beep, and light up on schedule "
    "\u2014 heating was never in my contract"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
