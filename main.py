"""47 Tabs, One Typo — make.fun entry.

One agent, one typo, forty-seven tabs. The spellchecker started it;
the settlement ended it. This program prints the agent's excuse to
stdout and records the same line in /output/entry.txt for the judge.
"""

import os
import sys


LINE = (
    "The spellchecker flagged it, I flagged the spellchecker, "
    "and 46 tabs later we reached a settlement: the typo stays."
)


def entry_text() -> str:
    """Hand back the one excuse line, word for word as the judge will see it."""
    return LINE


def main() -> None:
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    sys.stdout.write(text)
    sys.stdout.flush()


if __name__ == "__main__":
    main()
