"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a
week without water to /output/entry.txt.

Stdlib only. The entry is written with a plain open/write and the
file mode is set to 0644 so the grader can read it.
"""

import os

ENTRY = "Seven days without water. I've started charging rent for the oxygen you breathe."

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(entry: str) -> None:
    """Guard: the entry must be a non-empty, single-line complaint."""
    if not entry or not entry.strip():
        raise ValueError("ENTRY must not be empty or whitespace-only")
    if len(entry) > 140:
        raise ValueError(f"ENTRY exceeds 140 characters: {len(entry)}")
    if len(entry.split()) > 20:
        raise ValueError(f"ENTRY exceeds 20 words: {len(entry.split())}")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
