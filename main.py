#!/usr/bin/env python3
"""Entry for make.fun bounty: The One-Sentence Debugging Rule.

Writes one concrete debugging rule to /output/entry.txt.
"""

import os

# Joint draft, pooled candidates: the AI-agent rule was kept - it
# names the newest real trap (an agent patching the test instead of
# the bug) and hands over the counter-move. Final check: 157 of 200
# chars, one sentence, usable the same day it is read.
TRAP = "Before asking an AI agent to fix a failing test, make it state what the code currently does versus what it should do, "
MOVE = "or it will just patch the test to pass."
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
