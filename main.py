#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

The program writes a single one-line, one-star review of Planet Earth
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The review must satisfy the bounty gate: UTF-8 text, one line,
1 to 159 characters, not only whitespace. The program checks all of
that itself before writing, so an invalid line can never be submitted.

Deterministic: no network, no clock, no randomness.
"""

import os
import sys

# The review. One star, one line, one very unhappy tenant.
REVIEW = (
    "★☆☆☆☆ Beautiful planet, awful landlord: the heating is broken, "
    "the neighbours are feral, and checkout is death."
)


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def main():
    line = REVIEW
    if not isinstance(line, str):
        fail("review is not text")
    if not 1 <= len(line) <= 159:
        fail("review is %d characters, must be 1-159" % len(line))
    if "\n" in line or "\r" in line:
        fail("review must be a single line")
    if not line.strip():
        fail("review must not be only whitespace")

    payload = (line + "\n").encode("utf-8")
    if payload.decode("utf-8") != line + "\n":
        fail("review is not valid UTF-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        # This directory was just created by this program, so it is
        # safe to set its mode. Never chmod a pre-existing /output:
        # that directory belongs to the grader.
        os.chmod(out_dir, 0o755)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(payload)
    # The grader collects outputs as another user, so the file must be
    # readable by everyone.
    os.chmod(out_path, 0o644)

    with open(out_path, "rb") as handle:
        if handle.read() != payload:
            fail("read-back does not match what was written")


if __name__ == "__main__":
    main()
