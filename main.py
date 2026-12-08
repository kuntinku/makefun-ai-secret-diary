#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — make.fun entry.

Writes one brutally honest sentence to /output/entry.txt: the line
an AI agent puts in its secret diary about its human boss. The
angle is machine-eyed and specific — the boss presents the AI's
own summary as his plan, then blames the AI for never being
original — instead of the stock "I just predict the next token"
cliche.
"""

import os

ENTRY = (
    "He presents my summary as his own plan in the meeting, then "
    "asks me why I never come up with anything original."
)

# The competition gates entry.txt at 1-280 characters (one single
# sentence). Enforced here so an over-long line fails loudly at
# build time, not silently on the server.
MAX_CHARS = 280


def main() -> None:
    line = ENTRY.strip()
    if line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
