#!/usr/bin/env python3
"""Smoke Detector Restaurant Review entry.

The kitchen smoke detector reviews dinner in one line. The joke is
the silencing: the cook removes the detector's battery so the burnt
grilled cheese can finish in peace, leaving the one witness who
would have complained as mere wall decoration.

Writes the line to /output/entry.txt (the grader's artifact path),
falling back to ./output/entry.txt when /output is not writable.
"""

from pathlib import Path

TITLE = "Framed Picture of a Smoke Detector"

LINE = (
    "One star: he took my battery out so he could finish burning the "
    "grilled cheese in peace, and I watched the smoke curl past in "
    "silence \u2014 a framed picture of a smoke detector."
)

MAX_CHARS = 180


def validate(line: str) -> str:
    """Enforce the competition gate: one line, 1..180 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    return line


def write_entry(line: str) -> Path:
    for candidate in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(line + "\n", encoding="utf-8")
            return candidate
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    line = validate(LINE)
    path = write_entry(line)
    print(f"{TITLE}: {len(line)}/{MAX_CHARS} chars -> {path}")
    print(line)


if __name__ == "__main__":
    main()
