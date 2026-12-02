#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — v3 (video-game review).

Writes one plain-text line — a 1-star review of Planet Earth framed as a
video-game review — to /output/entry.txt. Deterministic: the same bytes on
every run. No arguments, no network, no dependencies.
"""

import os
from pathlib import Path

REVIEW = "★☆☆☆☆ Gorgeous graphics, unplayable game: a 30-year tutorial, servers that lag every ice age, and no uninstall button."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(REVIEW + "\n", encoding="utf-8")
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
