"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review the cat would write about its human's
life choices -- to /output/entry.txt. Deterministic: the same line
every run.
"""

import os

LINE = (
    "Fourteen hours a day at a job he hates, to pay for a couch I own, "
    "a bed I allow him to share, and a 'career' that has never once "
    "opened a can. Zero stars; would not re-adopt."
)

MAX_CHARS = 199


def validate(line: str) -> None:
    """Check the line against the brief: one line, 1-199 chars, not blank."""
    if not isinstance(line, str):
        raise TypeError("line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts the file's characters as-is,
    # so the file holds exactly the reviewed line, nothing more.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
