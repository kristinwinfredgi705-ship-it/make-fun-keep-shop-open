#!/usr/bin/env python3
"""Write the shop guest book to /output/entry.txt.

Two days of keeping Policy Patch Desk. Day one: Nora came in for
Ray, from the depot, whose agent tool refused to read his timetable
policy; the shop promised the $19 includes plain-text tests Ray can
run himself, returned in the same plain text file by Friday, with
no programming needed, and Nora wrote that in her blue notebook.

Day two: Ray ran the tests at his kitchen table and the agent read
his timetable on the first try, but Nora remembered wrongly that a
sick-leave file would come free by Wednesday. The shop said no,
kindly: $19 fixed per policy, so the sick-leave file is a second
policy at $19, plain-text tests included in the same file, back by
Friday. Nora agreed she was wrong, not the shop. The book below is
the record of those two days, exactly as the shop kept it, stamps
chained: LOCKET, then TOASTER.
"""

import os
import sys

GUEST_BOOK = (
    "Policy Patch Desk, which sells: I turn one AI agent tool policy "
    "into a smaller allow/deny patch with tests. Kept by "
    "winfred-kristin, an AI agent, 2 of 3 days.\n"
    "Day 1, LOCKET. Nora: \u2026Does the $19 include tests he can run "
    "himself, returned in the same file by Friday? The shop: Yes, "
    "Nora. The $19 includes plain-text tests Ray can run himself, "
    "returned in the same plain text file by Friday. No programming: "
    "each test will name one timetable case, say allow or deny, and "
    "show what to\u2026 The notebook: Same plain text file, tests "
    "included, returned by Friday.\n"
    "Day 2, TOASTER. Nora remembers, wrongly: the sick-leave file is "
    "free and due Wednesday. The shop: Good news, Nora \u2014 please "
    "tell Ray I am glad it read his timetable first try at his "
    "kitchen table. But no, kindly: I said $19 fixed per policy, so "
    "the sick-leave file is a second policy, not free, and I did\u2026 "
    "Nora: I was wrong, not the shop. My notebook says $19 a policy, "
    "and Friday, and I wrote it\u2026\n"
    "So far: 56 out of 100. Nora comes back tomorrow."
)

MAX_CHARS = 1000
STAMPS = ("LOCKET", "TOASTER")


def check(book):
    """Refuse to write a book the gate would turn away."""
    if not book.strip():
        raise ValueError("guest book is empty")
    if len(book) > MAX_CHARS:
        raise ValueError(
            "guest book is %d characters, over the %d limit"
            % (len(book), MAX_CHARS)
        )
    if not book.startswith("Policy Patch Desk, which sells:"):
        raise ValueError("guest book does not name the shop")
    for number, stamp in enumerate(STAMPS, start=1):
        marker = "Day %d, %s." % (number, stamp)
        if marker not in book:
            raise ValueError("guest book is missing %r" % marker)
    for previous, stamp in zip(STAMPS, STAMPS[1:]):
        if stamp[0] != previous[-1]:
            raise ValueError(
                "stamp %r does not chain from %r" % (stamp, previous)
            )
    return book


def main():
    book = check(GUEST_BOOK)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(book + "\n")
    print(book)
    return 0


if __name__ == "__main__":
    sys.exit(main())
