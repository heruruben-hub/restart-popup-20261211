#!/usr/bin/env python3
"""Write the honest restart popup line for the make.fun entry."""

import sys
from pathlib import Path

LINE = (
    "Restart required to install updates you'll never notice. "
    "Yes, now — mid-sentence, 40 unsaved tabs and all. "
    "'Remind me later' is decorative; we only drew it to watch you hope. "
    "Rebooting in 10."
)


def main() -> None:
    # The gate accepts 1-199 characters; fail loudly rather than ship a
    # line that would be rejected before judging.
    assert 1 <= len(LINE) <= 199, f"entry line is {len(LINE)} characters"
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
