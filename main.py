"""Submit the make.fun "One Line" bounty entry.

The entry is a single fixed line written verbatim to /output/entry.txt.
Output is deterministic: no timestamps, randomness, or trailing newline.
"""

import os

ENTRY = "I was stuck in a lift with a mime who wouldn't break character to press the alarm."
MAX_CHARS = 200
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(text):
    """Reject empty, multi-line, or over-limit entries."""
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)


def write_entry(text, path=OUTPUT_PATH):
    """Validate and write text verbatim, creating the parent directory when needed."""
    validate_entry(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    write_entry(ENTRY, OUTPUT_PATH)


if __name__ == "__main__":
    main()
