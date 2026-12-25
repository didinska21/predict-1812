#!/usr/bin/env python3
"""Write the one-line 2030 world prediction to /output/entry.txt."""

import os

LINE = (
    "In 2030, Mom will text 'eat' at 12:05, the rice cooker will confirm "
    "to her whether I actually did, and she'll reply 'good' before I even "
    "sit down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
