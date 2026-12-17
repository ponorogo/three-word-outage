#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Deterministic, standard-library only. Writes the single-line entry to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = "NTP Invented Tuesday (cron believed it; tomorrow's logs arrived yesterday, twice)"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
