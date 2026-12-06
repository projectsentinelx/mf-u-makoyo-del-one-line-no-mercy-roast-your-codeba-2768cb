#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase - Entry program.

Writes the one roast line to /output/entry.txt: UTF-8 text, 1 to 180 characters,
not only white space, and no trailing newline (the leaderboard's Size column is
the tie-break, so nothing is added past the last word).
"""

import os
import sys

CAP = 180


def write_entry(text: str) -> str:
    """Write text to /output/entry.txt, falling back to ./output when /output
    cannot be created or written (a local run without a writable root)."""
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            return path
        except OSError:
            continue
    raise SystemExit("no writable output directory")


def main() -> int:
    # The roast: one line, a specific flaw a developer has actually seen (an
    # endpoint issuing a query per row), and the team's euphemism for it.
    roast = "The endpoint fires 400 queries and the team calls it 'chatty', the way a hostage calls the gunman talkative"

    if not 1 <= len(roast) <= CAP or roast.isspace():
        raise SystemExit(f"roast is {len(roast)} chars; the gate takes 1..{CAP} non-space text")

    write_entry(roast)
    return 0


if __name__ == "__main__":
    sys.exit(main())
