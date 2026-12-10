#!/usr/bin/env python3
"""Robots Moved In — one-line joke entry.

Writes exactly one single-line joke to the output directory
(MAKEFUN_OUTPUT_DIR, default /output) as entry.txt and prints the
same line to stdout, byte-identical.
"""

import os
import stat

# The joke. One line, 57 characters, no trailing whitespace.
JOKE = "My smart kettle refuses to boil until I've had my coffee."

OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir() -> str:
    """Return the writable output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def emit_joke() -> str:
    """Write the joke to entry.txt and print it to stdout."""
    # Gate: the entry must be a single non-empty line within the
    # one-liner limit (1-240 chars, no embedded newline, not blank).
    if not (1 <= len(JOKE) <= 240):
        raise SystemExit(f"joke must be 1-240 characters, got {len(JOKE)}")
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be a single line")
    if not JOKE.strip():
        raise SystemExit("joke must not be blank")

    output_dir = resolve_output_dir()
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(JOKE)
    return JOKE


def main() -> int:
    emit_joke()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
