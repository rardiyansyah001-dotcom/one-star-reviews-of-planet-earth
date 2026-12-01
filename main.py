#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — v2.

Writes a single one-star review of Planet Earth to /output/entry.txt.
Deterministic: the same line every run, no randomness, no network, no input.
"""

import os

REVIEW = (
    "★☆☆☆☆ Great free trial, terrible subscription: the Wi-Fi drops every "
    "ice age, customer support went extinct, and cancelling costs your life."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = REVIEW + "\n"
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # chmod only the file this program created, never the /output directory.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
