#!/usr/bin/env python3
"""One Line to Your Younger Self.

Writes the single line to /output/entry.txt and prints it.
Deterministic: the same line every run.
"""

import os

ENTRY = "Kid, at nineteen you swore you’d be rich by twenty-five — you’re thirty, broke, and up at 3 a.m. writing one line for two dollars, and you wouldn’t trade a minute of it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
