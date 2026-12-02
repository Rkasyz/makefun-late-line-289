#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one funny excuse for being late to work to /output/entry.txt.

Gate (RULES.txt): the file must be UTF-8 text of 1 to 140 characters, not
only whitespace. The line is written with no trailing newline, atomically
(temp file in the same directory, fsync, os.replace), and read back to
confirm the exact bytes and the 0644 file mode before the program exits.
"""

import os
import stat
import sys
import tempfile

ENTRY = "The bus was on time. I wasn't on it."

MAX_CHARS = 140
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    """Enforce the gate on the entry text; raise ValueError on failure."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")


def main() -> int:
    validate(ENTRY)
    data = ENTRY.encode("utf-8")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")
    validate(written.decode("utf-8"))
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise ValueError(f"entry.txt mode is {oct(mode)}, expected 0o644")
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
