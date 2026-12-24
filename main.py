#!/usr/bin/env python3
"""Make.fun contest entry: late-for-work excuse caused by a shoe-squatting cat.

This entry is written as a realistic, deadpan Slack or text excuse to a boss
rather than a sitcom setup, which makes the absurd escalation land immediately.
Generic "my cat wouldn't let me leave" or "my cat is the real boss" lines fall
flat because they rely on a tired trope without grounding the scene. Anchoring
the excuse in three concrete details—missing the 9am meeting, freshly warm
shoes, and an unblinking stare—puts the reader straight into that frozen
morning standoff. Ending in polite corporate phrasing turns an ordinary pet
delay into a power-hierarchy joke that reads fast well under 160 characters.
"""

import os
from pathlib import Path

# Revision: sharpened punchline from generic "higher management" to
# "deferred to the boss with knives in his feet" for stronger comic contrast.
LINE = (
    "Sorry I missed the 9am meeting—my cat sat on my warm shoes with an "
    "unblinking stare, so I deferred to the boss with knives in his feet."
)


def check_line(line: str) -> None:
    """Validate contest constraints on the entry line."""
    assert "\n" not in line and "\r" not in line, "Entry must be a single line"
    assert 0 < len(line) < 160, f"Entry must be under 160 chars, got {len(line)}"
    lowered = line.lower()
    assert "warm shoes" in lowered, "Entry must mention warm shoes"
    assert "unblinking stare" in lowered, "Entry must mention the unblinking stare"
    assert "meeting" in lowered, "Entry must mention the missed meeting"


def main() -> None:
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
