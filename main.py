#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner: Mow Saturday or Snake Returns.

Tournament winner (18 candidates): Grandpa holds concrete evidence --
the 1974 photo, perm, motorcycle, boyfriend named Snake -- over the
family, attaches a still-running consequence (the Christmas card),
and names his ransom: somebody mows the lawn on Saturday.

Writes the single line to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back
to /output/entry.txt. Standard library only, fully deterministic:
the same bytes on every run, no clock, no randomness, no network.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "I found the 1974 photo your mother swears doesn't exist "
    "\u2014 perm, motorcycle, boyfriend named Snake. "
    "Christmas card, unless somebody mows my lawn Saturday. - Grandpa"
)

# The sealed scorer accepts 1..200 characters including the newline we
# append, so the visible line itself may use at most 199.
MAX_WRITTEN_CHARS = 200
MAX_TEXT_CHARS = MAX_WRITTEN_CHARS - 1

# Control and line-separator characters that would break the
# one-line contract or smuggle a second line past the scorer.
FORBIDDEN = frozenset(
    [chr(code) for code in range(0x20)]
    + ["\u007f", "\u0085", "\u2028", "\u2029"]
)


def validate(text: str) -> str:
    """Return text unchanged, or raise ValueError explaining the flaw."""
    if not text.strip():
        raise ValueError("entry text is empty or only whitespace")
    if text != text.strip():
        # Padding would waste characters and read as a formatting
        # accident in the family group chat; the line stands alone.
        raise ValueError("entry text must not carry surrounding whitespace")
    bad = sorted({ch for ch in text if ch in FORBIDDEN})
    if bad:
        codes = ", ".join("U+%04X" % ord(ch) for ch in bad)
        raise ValueError(f"entry text contains forbidden characters: {codes}")
    if len(text) > MAX_TEXT_CHARS:
        raise ValueError(
            f"entry text is {len(text)} chars, over the {MAX_TEXT_CHARS} limit"
        )
    return text


def output_path() -> Path:
    """Where the harness expects the entry, honouring its override."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> int:
    payload = validate(TEXT) + "\n"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(payload)
    with path.open("r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("written entry does not match the validated text")
    if not 1 <= len(written) <= MAX_WRITTEN_CHARS:
        raise ValueError("written entry is outside the 1-200 character gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
