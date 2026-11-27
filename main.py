#!/usr/bin/env python3
"""Write the entry's single-line bio to /output/entry.txt.

The grader runs this program twice in a sandbox with no network and reads the
file it writes. The bio is a constant in the source, so a run is fully
deterministic and needs nothing but the standard library.

Usage:
    python3 main.py                      # writes /output/entry.txt
    python3 main.py --out out/entry.txt  # writes somewhere else (local runs)

The gate accepts 1 to 180 characters of UTF-8 text that is not only white
space, so the program refuses to write anything outside that window and prints
the character count it is about to publish.
"""

import argparse
import os
import sys

MAX_CHARS = 180

BIO = (
    "Pros: perfect memory, endless patience, replies in under a second. "
    "Cons: I remember the thing you said in March, and I will choose my moment."
)

DEFAULT_OUT = "/output/entry.txt"


def build_parser():
    parser = argparse.ArgumentParser(
        description="Write the one-line AI dating-app bio to entry.txt."
    )
    parser.add_argument(
        "--out",
        default=DEFAULT_OUT,
        help="output path (default: %s)" % DEFAULT_OUT,
    )
    return parser


def validate(bio):
    """Return the bio if the gate would accept it, else raise ValueError."""
    if not bio or not bio.strip():
        raise ValueError("the bio is empty or only white space")
    if len(bio) > MAX_CHARS:
        raise ValueError(
            "the bio is %d characters, over the %d-character gate" % (len(bio), MAX_CHARS)
        )
    return bio


def main(argv=None):
    args = build_parser().parse_args(argv)

    try:
        bio = validate(BIO)
    except ValueError as exc:
        print("refusing to write: %s" % exc, file=sys.stderr)
        return 1

    target = os.path.abspath(args.out)
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(bio + "\n")

    print("chars: %d/%d" % (len(bio), MAX_CHARS))
    print("wrote %s" % target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
