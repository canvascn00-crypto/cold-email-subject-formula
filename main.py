#!/usr/bin/env python3
"""Cold Email Subject Line Formula — write the entry to /output/entry.txt.

Deterministic, standard-library only, no network access. The entry is
UTF-8, 2 line(s), within the 1-280 character gate and
the 39-word limit.
"""

import os
from pathlib import Path

TEXT = 'Formula: {Name} — {specific detail}: one fix for {metric}, no {big change}\nExample: Maya — checkout forces signup first: one fix for drop-off, no redesign'


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    assert len(TEXT.split()) <= 39
    assert TEXT.count("\n") == 1
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
