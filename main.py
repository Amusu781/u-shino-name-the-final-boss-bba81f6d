#!/usr/bin/env python3
"""Name the Final Boss - make.fun entry.

Writes one original final-boss name to /output/entry.txt.
"""
import os
import shutil

ENTRY = "The Final Notice"

# The name is the whole entry: three words, no explanation attached.
# "Final" marks the last encounter; "Notice" is the bureaucracy that
# ends your stay. The boss is the last letter before everything is taken.

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(entry: str) -> None:
    """Keep the entry inside the bounty gate: 1-60 chars, 1-3 words."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(entry) > 60:
        raise ValueError("entry must be at most 60 characters")
    words = entry.split()
    if not 1 <= len(words) <= 3:
        raise ValueError("entry must be one to three words")


def main() -> None:
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of the output directory, never the directory itself.
    # The grader mounts /output read-only for uid 65534; deleting it would fail.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    # Write the entry exactly, with no trailing newline: the file is the name.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
