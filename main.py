#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes a single museum wall card, one sentence long, to /output/entry.txt:
a year-3026 gallery label explaining the 2026 household habit of keeping
a grocery bag stuffed with other grocery bags beneath the kitchen sink.
"""

import os

PLACARD = (
    "In 2026, households kept a thin polyethylene grocery bag beneath the "
    "kitchen sink, stuffed with dozens of identical bags saved for reuse "
    "and never reused, as their entire emergency supply of bags."
)


def main():
    # The grader collects /output/entry.txt; MAKEFUN_OUTPUT_DIR (or
    # OUTPUT_DIR) lets the same program run locally for verification
    # without touching /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(PLACARD)
    os.chmod(path, 0o644)
    print("wrote %d characters to %s" % (len(PLACARD), path))


if __name__ == "__main__":
    main()
