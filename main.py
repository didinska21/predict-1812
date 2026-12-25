#!/usr/bin/env python3
"""Write the one-line 2030 world prediction to /output/entry.txt."""

import os

LINE = (
    "In 2030, Mom texts 'eat' at 12:05. The rice cooker tells her I "
    "haven't. She replies 'I know. It's keeping yours warm' — from 800 "
    "km away."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
