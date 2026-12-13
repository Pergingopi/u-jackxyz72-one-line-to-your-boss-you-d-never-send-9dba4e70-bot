#!/usr/bin/env python3
"""One line to your boss you'd never send.

The joke is built from the evidence left behind by one exact moment: a
spreadsheet presented upstairs as somebody else's breakthrough, while its
tab name and first cell still carry the author's fingerprints. Keeping the
accusation and the evidence as separate fragments makes the single line
easy to audit against the 200-character gate before anything is written.

Stdlib only, no network, no third-party imports.
"""

import os
from dataclasses import dataclass
from pathlib import Path

MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"
OUTPUT_MODE = 0o644


@dataclass(frozen=True)
class Moment:
    """The unsent message, split into charge and proof."""

    charge: str
    evidence: str

    def line(self) -> str:
        return f"{self.charge} {self.evidence}"


MOMENT = Moment(
    charge=(
        "Bold of you to present my spreadsheet as your "
        "'weekend breakthrough'"
    ),
    evidence=(
        "when the tab still says DRAFT_mine_do_not_share and cell A1 "
        "has my name in bold."
    ),
)


def validate(line: str) -> str:
    """Enforce the gate: one UTF-8 line, 1..200 chars, not blank."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable
    return line


def destination() -> Path:
    """Grader mount point when present, local output/ otherwise.

    The output folder itself is never deleted; only the entry file
    inside it is written.
    """
    mount = Path("/output")
    if mount.is_dir():
        return mount / OUTPUT_NAME
    local = Path("output")
    local.mkdir(parents=True, exist_ok=True)
    return local / OUTPUT_NAME


def emit(line: str, path: Path) -> Path:
    path.write_text(line + "\n", encoding="utf-8")
    os.chmod(path, OUTPUT_MODE)
    return path


def main() -> None:
    emit(validate(MOMENT.line()), destination())


if __name__ == "__main__":
    main()
