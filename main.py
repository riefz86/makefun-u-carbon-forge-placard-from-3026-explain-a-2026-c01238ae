#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes a single museum wall card, one sentence long, to ``entry.txt``:
a year-3026 gallery label explaining the 2026 household habit of keeping
a grocery bag stuffed with other grocery bags beneath the kitchen sink.

Determinism
-----------
The placard text is a fixed literal: no clock, no randomness, no locale,
no input is read anywhere in this program.  Every run therefore writes
the exact same 196 bytes to ``entry.txt``, byte for byte, so the grader
sees an identical file no matter when or where the program is executed.
"""

import os

# Fragments of the single placard sentence, joined in order by
# :func:`build_placard`.  Kept as separate literals only so the sentence
# stays readable in the source; the joined text is the entry verbatim.
_PLACARD_PARTS = (
    "In 2026, households kept a thin polyethylene grocery bag beneath the ",
    "kitchen sink, stuffed with dozens of identical bags saved for reuse ",
    "and never reused, as their entire emergency supply of bags.",
)


def build_placard():
    """Return the museum wall card: one sentence, 196 characters."""
    text = "".join(_PLACARD_PARTS)
    # Guard the entry contract at build time: exactly one sentence,
    # ending with its single full stop, and no line breaks.
    if text.count(".") != 1 or not text.endswith(".") or "\n" in text:
        raise ValueError("placard must be a single sentence on one line")
    return text


def resolve_output_dir():
    """Return the directory that receives ``entry.txt``.

    The grader collects ``/output/entry.txt``; ``MAKEFUN_OUTPUT_DIR``
    (or ``OUTPUT_DIR``) lets the same program run locally for
    verification without touching ``/output``.
    """
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR", "/output")
    )


def write_entry(text, out_dir):
    """Write *text* to ``entry.txt`` inside *out_dir* and return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    placard = build_placard()
    path = write_entry(placard, resolve_output_dir())
    print("wrote %d characters to %s" % (len(placard), path))


if __name__ == "__main__":
    main()
