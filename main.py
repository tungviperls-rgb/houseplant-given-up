#!/usr/bin/env python3
"""Write the one-line houseplant entry to entry.txt in the output dir."""

import os
from pathlib import Path

LINE = (
    "You set a watering alarm for Sundays, snoozed it 14 times, "
    "then called me low-maintenance. I am now. I need nothing."
)


def main() -> None:
    # An empty MAKEFUN_OUTPUT_DIR would resolve to the cwd; fall back instead.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
