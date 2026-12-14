#!/usr/bin/env python3
"""Write one short excuse for being late to /output/entry.txt.

Chosen from ten candidates scored on wit, believability, specific voice,
and one-glance readability. The fridge-keys line won: a concrete morning
image, self-deprecating without meanness, and plausible enough to send
to a boss, teacher, friend, or partner.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my keys were in the fridge, next to the coffee "
    "I was absolutely sure I'd already drunk."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    assert "\n" not in EXCUSE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
