#!/usr/bin/env python3
"""Write a laptop's excuse as it dies at 1% battery to /output/entry.txt.

Entry for make.fun's "The One Percent Excuse" bounty.
"""

import os

LINE = "I carried your 63 tabs, your 4K render, and this entire meeting on one percent and pure spite. I'm not dying - I'm going out a legend."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
