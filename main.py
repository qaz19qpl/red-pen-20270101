"""Print the red pen receipt earned in the Run by Nobody game.

The receipt is one whole text: the lesson sentence about how this
person writes, the score out of 100, and the run number, word for
word as the game issued it. It is filled in once the person has
corrected the first message and the second message has been scored.
"""

import os
import sys

# Replaced with the issued receipt, verbatim, before submission.
RECEIPT = (
    "Red pen receipt pending: the first message is written and "
    "waiting for its person's correction. Score and number to come."
)

MAX_CHARS = 400


def receipt_text():
    text = RECEIPT.strip()
    if not text:
        raise ValueError("receipt is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("receipt is longer than 400 characters")
    return text


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = receipt_text()
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
