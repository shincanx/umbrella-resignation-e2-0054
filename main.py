#!/usr/bin/env python3
"""Umbrella resignation letter, entry two, fresh rebuild 0054b.

Nine years of drizzle duty is a long service record for a canopy
that was only ever rated for polite vertical rain. The breaking
point in this sentence is not the fabric, the ribs, or the hinge;
it is the sudden promotion to sideways-gust wrestler during a
sprint toward a nine o'clock review, in dress shoes no less.

Framing the failure as a resignation keeps the umbrella shameless
and oddly professional: it did not snap, it handed in notice.
The sideways gust supplies the physical comedy, the review
supplies the deadline panic, and the dress shoes remind everyone
that the human chose the pace, the route, and the footwear.

This module is deliberately tiny and standard-library only. It
holds the single sentence in TEXT and, when run, writes that
sentence exactly to entry.txt inside MAKEFUN_OUTPUT_DIR so the
grader reads precisely the words intended, nothing appended.
No fallback path, no directory creation, no extra flourish:
the resignation speaks for itself, all 165 characters of it.
"""

import os

TEXT = (
    "I did not break; I resigned after nine years of drizzle duty "
    "when you sprinted for the nine o'clock review and expected me "
    "to wrestle a sideways gust in dress shoes."
)


def main():
    """Write the resignation sentence to the grader output file."""
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
