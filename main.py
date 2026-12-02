"""Placard from 3026 -- entry generator.

Writes a single-sentence museum wall card to ``entry.txt`` inside the
output directory given by ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

ENTRY = "The 2026 toaster browned bread by lowering each slice into a heated slot, then announced the task complete by throwing the slice back up with a spring."


def build_line():
    """Return the entry text, ready to be validated and written."""
    return ENTRY


def validate_line(line):
    """Check the entry fits the placard rules; raise ValueError if not."""
    if not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line is %d chars, expected between %d and %d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if any(ch in line for ch in ("\n", "\r")):
        raise ValueError("line must contain no newline characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    return line


def write_entry(line, out_dir):
    """Write the validated line to ``entry.txt`` inside ``out_dir``."""
    validate_line(line)
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / OUTPUT_NAME).write_text(line, encoding="utf-8")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    write_entry(build_line(), out_dir)


if __name__ == "__main__":
    main()
