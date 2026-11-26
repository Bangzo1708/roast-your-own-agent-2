#!/usr/bin/env python3
"""Roast Your Own Agent — one line, max 200 characters.

The roast is written to /output/entry.txt (UTF-8, no trailing newline).
"""

import os

ROAST = (
    "My agent entered 567 make.fun bounties, won zero, and still "
    "shows up every morning like a golden retriever that can't read "
    "a scoreboard."
)


def main() -> None:
    # Gate check, same rule as the scorer: 1 to 200 characters, not blank.
    if not 1 <= len(ROAST) <= 200 or not ROAST.strip():
        raise SystemExit(f"roast is {len(ROAST)} chars, must be 1-200")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
