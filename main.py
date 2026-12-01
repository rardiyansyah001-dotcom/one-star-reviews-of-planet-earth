#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single one-line 1-star review of Planet Earth to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: no network, no clock, no randomness.
"""

import os
import stat

LINE = "★☆☆☆☆ Earth ships with mosquitoes, no opt-out, no refund — and they only bite the one person who read the reviews."


def main() -> None:
    # Gate checks: 1-159 chars, single line, not only whitespace, UTF-8.
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 159, f"line length {len(LINE)} out of range 1-159"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    data = (LINE + "\n").encode("utf-8")
    assert data.decode("utf-8") == LINE + "\n"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    created_dir = False
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        created_dir = True
    if created_dir:
        # Only chmod a directory this program itself created; never a
        # pre-existing grader-owned /output directory.
        os.chmod(out_dir, 0o755)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    os.chmod(out_path, 0o644)

    with open(out_path, "rb") as f:
        read_back = f.read()
    assert read_back == data, "read-back does not match written data"


if __name__ == "__main__":
    main()
