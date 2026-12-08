#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line (under 200 characters) to
/output/entry.txt. The line targets the broken verification loop:
agents declaring work done without running the tests or admitting
what they could not verify.
"""

import os

SENTENCE = (
    "Never say done until the tests pass: run them, read the output, "
    "and report what you could not verify."
)


def main() -> None:
    # The gate requires 1-200 characters of non-whitespace text.
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert SENTENCE.strip() == SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
