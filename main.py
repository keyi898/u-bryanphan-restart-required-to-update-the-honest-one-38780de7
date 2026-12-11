#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt, or
an explicit output path given as the first argument).

Python 3 standard library only. Deterministic. No network.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Restart Required to Install Updates. Your 47 unsaved tabs and your "
    "3-hour render at 99% are about to die \u2014 all so your Settings "
    "icon can get a fresh new look. Restart now?"
)

MAX_CHARS = 199


def resolve_output_path(argv):
    """Return the path entry.txt should be written to."""
    if len(argv) > 1:
        return Path(argv[1])
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main(argv):
    # Gate checks, asserted before writing anything.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}"
    )
    assert ENTRY.strip(), "entry must not be only whitespace"
    encoded = ENTRY.encode("utf-8")  # raises if not valid UTF-8
    assert encoded.decode("utf-8") == ENTRY

    out = resolve_output_path(argv)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(encoded)
    print(f"Wrote {len(ENTRY)} characters to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
