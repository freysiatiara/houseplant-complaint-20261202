"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a
week without water to /output/entry.txt.

Stdlib only. The entry is written with a plain open/write and the
file mode is set to 0644 so the grader can read it.
"""

import os

ENTRY = "Seven days without water. I've started charging rent for the oxygen you breathe."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
