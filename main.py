"""Entry program for make.fun competition "Sorry About the API Bill".

Reads the entry text from entry.txt (shipped in this repo) and writes it to
/output/entry.txt, where the competition's sealed scorer reads it. The entry
is a single message, at most 20 words, from an AI coding agent to its human
after burning the whole month's API budget overnight.
"""

import os
import sys

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
DEFAULT_OUTPUT_DIR = "/output"


def load_entry() -> str:
    with open(ENTRY_FILE, "r", encoding="utf-8") as f:
        return f.read().strip()


def validate_entry(entry: str) -> None:
    """Enforce the competition's gate: 1-140 characters, at most 20 words.

    The sealed scorer only accepts UTF-8 text of 1 to 140 characters that is
    not only whitespace, and the bounty caps the message at 20 words, so
    refuse to write anything that would fail the gate instead of submitting
    a doomed entry.
    """
    if not entry or not entry.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(entry) > 140:
        raise ValueError(f"entry is {len(entry)} characters, over the 140 cap")
    words = entry.split()
    if len(words) > 20:
        raise ValueError(f"entry is {len(words)} words, over the 20-word cap")
    print(f"entry validated: {len(words)} words, {len(entry)} characters")


def main() -> int:
    output_dir = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT_DIR
    entry = load_entry()
    validate_entry(entry)
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
