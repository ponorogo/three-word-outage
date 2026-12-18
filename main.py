#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest Three-Word Production Outage Alert".

Writes a single line (at most 140 characters): a three-word outage
alert followed by a short reason in parentheses.
"""

import os
from pathlib import Path

ENTRY = "Captcha Chose Robots (humans failed traffic lights; bots passed with honors)"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
