#!/usr/bin/env python3
"""One line: the funniest reason I am running late today.

The excuse has to land cold, with no setup: a small vivid scene,
an unexpected turn, and the punchline saved for the very end.
A goose running a toll booth on my own driveway gives all three --
the bird is the traffic, the sandwich is the fare, and waiting
for change from a goose is the part nobody sees coming.
"""

import os
import sys

# The entry, assembled from its beats so each one stays readable:
# the apology, the ambush, the toll, and the final indignity.
_BEATS = [
    "Sorry I'm late — a goose seized my driveway, ",
    "charged me one sandwich as a toll, ",
    "and then made me wait while it checked for change.",
]
ENTRY = "".join(_BEATS)

# The gate allows 1 to 200 characters of UTF-8 text.
LIMIT = 200


def destination():
    """Where the harness expects the entry text to be written."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check(text):
    """Fail loudly rather than hand the judge a broken line."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= LIMIT, "entry must be 1 to 200 characters"


def run():
    check(ENTRY)
    target = destination()
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # Read it back: what the judge sees must be exactly this line.
    with open(target, "r", encoding="utf-8") as handle:
        assert handle.read() == ENTRY + "\n", "written entry changed"
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(run())
