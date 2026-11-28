#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes one line to /output/entry.txt: the office printer's comeback
to the paper jams, the cryptic error codes and the thumps. No network,
no randomness, no dependencies.
"""

import os
from pathlib import Path

# One sentence, one read: the machine counted every sheet it ever fed,
# got thanked zero times, and kept a sheet as a tip. The entry file ends
# with a newline; the line itself stays within the 1-240 character gate.
LINE = "Error 51: after 41,208 sheets and zero thank-yous, I kept one for myself \u2014 call it a tip."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
