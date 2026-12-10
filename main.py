#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — entry program.

Writes one horror story for developers (a single sentence, 153 characters)
to /output/entry.txt, or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set.
Deterministic, standard library only, no network, no randomness, no clock.
"""

import os

ENTRY = "Friday night, I deployed to production, ran rm -rf in the wrong folder, and learned our only database backup was just a screenshot of the restore button."

# The story names two real dev nightmares at once: rm -rf in the wrong folder
# and a database backup that was never a backup at all.
# The Friday-night deploy is what makes it land — everyone knows that feeling.


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
