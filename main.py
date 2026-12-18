#!/usr/bin/env python3
"""Funniest one-line status update from an agent stuck on day three.

The joke needs one concrete escalation: a promised five-minute fix
that has grown its own roadmap and standups, ending on the quiet
twist that the bug is now familiar enough to greet by name.
"""

import os
from pathlib import Path

LINE = (
    "Day three update: the five-minute fix has a roadmap, "
    "two standups, and a bug I now greet by name."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.count(".") == 1, "entry must be a single sentence"
    assert "\n" not in LINE, "entry must be one line"
    assert LINE.isascii(), "plain ASCII keeps the gate unambiguous"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
