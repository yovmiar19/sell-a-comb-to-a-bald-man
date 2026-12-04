#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun bounty entry.

Writes a single dead-straight sales line to /output/entry.txt.
No external dependencies; deterministic; completes instantly.
"""

import os

LINE = (
    "Sunscreen for vampires \u2014 SPF 100, only $5, "
    "so you can finally watch a sunrise without turning to ash."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
