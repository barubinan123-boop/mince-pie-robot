"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes the family robot's one-line excuse for eating the last mince
pie on Christmas morning to /output/entry.txt.
"""

import os

EXCUSE = (
    "At 06:14 my Boxing Day leftovers routine ran 24 hours early and "
    "cleared the last mince pie while Gran buttered toast for it. "
    "Dad is on pudding guard now."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    """Guard the gate: one non-empty UTF-8 line of at most 160 chars."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, over {MAX_CHARS}")
    text.encode("utf-8")


def main():
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
