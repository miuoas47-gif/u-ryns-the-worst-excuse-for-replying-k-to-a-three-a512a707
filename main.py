#!/usr/bin/env python3
"""Write one funny one-line excuse for replying 'k' to a three-paragraph message.

Deterministic, stdlib only, no network. Writes plain text to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: local out/entry.txt).
"""

import os
from pathlib import Path

ENTRY = (
    "I read your three paragraphs twice and drafted a reply so thoughtful it needed "
    "footnotes, then my thumb got stage fright and peer-reviewed the whole thing down to 'k'."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280 gate"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
