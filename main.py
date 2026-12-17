"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os
from pathlib import Path

TEXT = (
    "Formula: {Name} — {specific detail}: one fix for {metric}, no {big change}\n"
    "Example: Maya — checkout forces signup first: one fix for drop-off, no redesign"
)


def main() -> None:
    # Gate: at most 280 characters and fewer than 40 words, two lines.
    assert TEXT.count("\n") == 1
    assert len(TEXT) <= 280, len(TEXT)
    assert len(TEXT.split()) < 40, len(TEXT.split())
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
