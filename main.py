#!/usr/bin/env python3
"""One Line, One Chill - make.fun entry.

Writes a single original horror sentence to /output/entry.txt.
Deterministic: the same sentence is written on every run.
Standard library only; no network access.
The scare is one concrete, quietly impossible image: a piano being played
in a flat it no longer lives in. The dread comes from what the line
withholds - who is playing, and where the music is really coming from -
and the last word, "moved", lands the turn. No mirror, no doll, no
basement: the horror is domestic, specific, and already inside the house.
"""

import os

# One sentence, 117 characters. The piano is named twice on purpose: the
# repetition is what makes the impossibility land - the same piano, in two
# places at once.
SENTENCE = (
    "The tenant in the flat below me plays my piano every night "
    "at three a.m., and I took that piano with me when I moved."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
