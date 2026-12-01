#!/usr/bin/env python3
"""Write the funniest gym excuse to /output/entry.txt.

One line, deterministic, standard library only.
"""

import os
import sys

ENTRY = (
    "I skipped the gym because my smartwatch congratulated me "
    "on closing my rings just for walking to the fridge."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Check the entry line against the competition gate before writing."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # No control characters other than the line ending we add ourselves.
    bad = [c for c in line if ord(c) < 32 or ord(c) == 127]
    if bad:
        raise ValueError("entry contains control characters: %r" % (bad,))
    # Clean UTF-8 round-trip: encode and decode back to the same text.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry does not round-trip as UTF-8")


def digest(raw: bytes) -> str:
    """SHA-256 hex digest of the exact bytes written to disk."""
    import hashlib

    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")

    validate(ENTRY)

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Re-read and verify exactly what was written.
    with open(out_path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    if text != ENTRY + "\n":
        raise ValueError("written file does not match the entry")
    if len(text.rstrip("\n")) != len(ENTRY):
        raise ValueError("written entry length mismatch")
    # Report the digest of the exact bytes on disk for the record.
    print("sha256: %s" % digest(raw))

    print("wrote %s (%d chars)" % (out_path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
