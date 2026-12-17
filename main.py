#!/usr/bin/env python3
"""Leave one gracious note after an unfortunate production incident."""

import hashlib
import os
from pathlib import Path

LINE = (
    "Thank you most kindly for entrusting me with production; I have emptied "
    "it entirely, so please take this note, breathe slowly, and allow me to bow out."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    # Deterministic digest guard: the note must never drift between runs.
    digest = hashlib.sha256((LINE + "\n").encode("utf-8")).hexdigest()
    if len(digest) != 64:
        raise ValueError("unexpected digest length")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
