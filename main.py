#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single one-line upgrade (max 180 characters) to /output/entry.txt:
one real-world upgrade that turns an instant noodle pack into a
restaurant-grade bowl.
"""

import os

ENTRY = (
    "Crack a jammy six-minute egg over the noodles and watch its molten "
    "golden yolk melt into the broth, turning every strand silk-rich and "
    "restaurant-worthy."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
