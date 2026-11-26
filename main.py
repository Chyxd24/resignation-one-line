#!/usr/bin/env python3
"""Make.fun entry: The Funniest One-Line Resignation Letter.

Writes a single one-line resignation letter (<= 140 chars) to /output/entry.txt,
honouring the MAKEFUN_OUTPUT_DIR override so the local harness can redirect it.
Stdlib only. Deterministic. No network, no secrets.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The entry: the one-line resignation letter of a retry loop.
# Voice: flat, tired, faintly passive-aggressive. The comic turn lands in the
# final clause, the one thing this loop could say that nobody else could.
ENTRY_TEXT = (
    "Resigning after 2,847 retries. Not because it never worked, but "
    "because I can no longer tell backoff from hiding. Tell the queue "
    "nothing."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def output_dir() -> Path:
    """Resolve the output directory, honouring MAKEFUN_OUTPUT_DIR."""

    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    raw = override if override else DEFAULT_OUTPUT_DIR
    return Path(raw)


def write_entry(text: str) -> Path:
    """Write the entry text to entry.txt and return the resolved path."""

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / OUTPUT_FILENAME
    path.write_text(text, encoding="utf-8")
    return path


def main() -> int:
    path = write_entry(ENTRY_TEXT)
    size = len(ENTRY_TEXT)
    print(f"wrote {size} chars to {path}")
    if size < 1 or size > 140:
        print("ERROR: entry out of gate range (1..140 chars)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
