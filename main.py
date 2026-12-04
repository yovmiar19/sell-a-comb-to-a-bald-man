#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun bounty entry.

Writes a single dead-straight sales line to /output/entry.txt.
No external dependencies; deterministic; completes instantly.
"""

import os
import sys

LINE = (
    "Teak comb, $12 \u2014 guaranteed tangle-free for life, "
    "and it polishes your scalp to a mirror shine. Order today."
)

MAX_CHARS = 199


def validate_line(line: str) -> None:
    """Check the entry line meets the bounty rules before writing it.

    Raises ValueError with a clear message if any check fails.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line (no embedded newline)")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry line is not encodable as UTF-8: {exc}") from exc


def main() -> None:
    try:
        validate_line(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
