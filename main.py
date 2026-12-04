#!/usr/bin/env python3
"""The excuse you blurt out after wiping production.

Writes a single line -- the excuse a developer offers in the first
second after deleting the production database -- to /output/entry.txt.

Deterministic: the same line every run, no network, no randomness,
no input files. The program only writes inside /output.

How to run
----------
    python3 main.py

That writes the excuse to /output/entry.txt (creating /output if it
does not exist yet). Run it twice and the file is byte-identical both
times; check with `sha256sum /output/entry.txt`. Requires Python 3.8+
and nothing else -- no third-party packages, no network access.
"""

import os

EXCUSE = (
    "In my defence, the terminal said 'Are you sure?' "
    "and I have never once read a prompt all the way through."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
