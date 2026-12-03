#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse as plain text to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: local out/entry.txt).
Deterministic, stdlib only, no network, no arguments.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry \u2014 I read all three paragraphs twice, felt genuinely moved, "
    "then replied 'k' because my brain filed your heartfelt essay under "
    "Terms & Conditions and just hit Accept."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
