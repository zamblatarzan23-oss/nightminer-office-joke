"""The One-Sentence Office Joke-Off entry generator.

Writes a deterministic, single-sentence office-life joke (under 200 UTF-8
characters) to the competition output path.
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    "I forgot to mute for one sigh in Monday's stand-up, "
    "and now I own the action item to optimize Q3 morale."
)


def resolve_output_path() -> Path:
    """Return the target path for entry.txt without escaping local workspaces."""
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    if override:
        return Path(override)
    if os.name == "posix" and Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def validate_entry(text: str) -> str:
    """Validate competition gate rules: UTF-8, 1..199 chars, non-whitespace."""
    if not text or not text.strip():
        raise ValueError("Entry must contain non-whitespace text.")
    if not (1 <= len(text) <= 199):
        raise ValueError(f"Entry length {len(text)} must be between 1 and 199 characters.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    text.encode("utf-8")
    return text


def main() -> Path:
    entry = validate_entry(ENTRY)
    out_path = resolve_output_path()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(entry.encode("utf-8"))
    return out_path


if __name__ == "__main__":
    main()
