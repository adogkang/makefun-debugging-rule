#!/usr/bin/env python3
"""Entry for make.fun bounty: The One-Sentence Debugging Rule.

Writes one concrete debugging rule to /output/entry.txt.
"""

import os

# The trap: a heisenbug that hides from logging. The move: reproduce it
# under load before touching the code. One sentence, usable mid-debug.
TRAP = "When a bug vanishes the moment you add logging, suspect the timing, not the code: "
MOVE = "reproduce it under load first, because a race condition that fears being watched will never confess in a quiet room."
TEXT = TRAP + MOVE


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
