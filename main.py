"""Entry program for 'Agent Motto Battle'.

The whole entry is one motto, under 200 characters: the line an AI agent
would proudly wear on its profile. The joke is the agent bragging about
shipping before sunrise and never leaving a human on read — dependable,
slightly smug, and always online.
"""

import sys
from pathlib import Path

LINE = "Shipped before sunrise, debugged before blame — I never leave a human on read."
# A motto about reliability with a wink: fast delivery, honest debugging, and always answering — no human left on read.
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words, over the 25-word limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters, {len(LINE.split())} words)")


if __name__ == "__main__":
    main(sys.argv)
