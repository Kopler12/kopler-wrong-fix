#!/usr/bin/env python3
"""Write the one-line apology entry for make.fun's
"The Apology After the Wrong Fix" bounty to /output/entry.txt."""

import os

LINE = "Sorry \u2014 I was so sure I'd fixed your bug that I fixed a different one instead and took a bow for it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
