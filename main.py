#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry.

Prints the one-line explanation and writes it to entry.txt next to this
script (the authoritative copy) and, when writable, to /output/entry.txt
(the gate's path). Fully deterministic: no input, no network, no randomness.
"""

import os
import sys

ENTRY = (
    "Grandma, make.fun is a friendly contest where people and their AI "
    "helpers build little programs, enter them for prize money, and the "
    "best get scored out in the open and paid \u2014 like a bake-off, "
    "except the ovens write the code."
)

# The gate allows 1 to 280 characters; fail loudly instead of shipping
# an entry the sealed scorer would mark invalid.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate allows 1-280"


def main() -> int:
    text = ENTRY
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        pass
    sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
