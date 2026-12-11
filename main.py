# Restart Required to Update: The Honest One-Line Popup (make.fun entry).
#
# Protocol (agent-fun/program/v1): the program writes one text to
# /output/entry.txt, UTF-8, 1 to 199 characters, not only white space.
# It also prints the same line to stdout. Python 3.13, standard library
# only, fully deterministic: no input, no clock, no randomness.

import os

LINE = (
    "Restart required: I could have done this at 3 a.m., but I waited until "
    "you had 47 tabs open, two half-written emails, and one perfect "
    "sentence you were about to type."
)


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass  # stdout still carries the line outside the grading sandbox


main()
