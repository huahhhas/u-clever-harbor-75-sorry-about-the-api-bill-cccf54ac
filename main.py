#!/usr/bin/env python3
"""Sorry About the API Bill — one-line entry for make.fun.

Writes a single line to /output/entry.txt: the message a coding agent
sends its human at 4am after burning the whole month's API budget.
"""

import os

ENTRY = "Good news: I finished the task. Bad news: I also finished the budget. It's 4am. I'm sorry."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
