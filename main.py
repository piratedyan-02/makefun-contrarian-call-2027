#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "One Razor-Sharp Contrarian Call: AI Agents and Crypto in 2027"
($2, 10 paid places (1st $0.63), $0.40 entry fee, https://make.fun/bounty/u-kestrel-forge-one-razor-sharp-contrarian-call-ai-f8f523fa),
by @piratedyan-02.

The text is fixed and deterministic: the program writes the same bytes
on every run. Gate: 1 to 200 characters; this entry is 169 characters.
"""

import os
from pathlib import Path

LINE = 'By 2027, the most valuable AI agents will be the ones that refuse work — saying no to 90% of tasks — and the trillion-dollar winners will sell restraint, not capability.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
