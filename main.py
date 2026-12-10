"""One-line excuse for being late, served warm."""

import os
from pathlib import Path


def build_excuse() -> str:
    culprit = "my toddler hid my shoe in the rice cooker"
    consequence = "I arrived smelling like steamed jasmine and shame"
    return f"Sorry I'm late — {culprit}, so {consequence}."


def validate(line: str) -> str:
    # Normalize any stray whitespace so the entry is a single clean line.
    line = " ".join(line.split())
    assert line, "excuse must not be empty"
    assert 95 <= len(line) <= 120, (
        f"excuse is {len(line)} chars; it must be between 95 and 120"
    )
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    line = validate(build_excuse())
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
