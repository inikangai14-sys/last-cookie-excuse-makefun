"""Last Cookie Excuse entry.

Writes one family-friendly excuse line for eating the last
Christmas cookie to the make.fun output file.
"""

import os
from pathlib import Path

ENTRY = (
    "The last Christmas cookie saw every present I wrapped. "
    "It knew too much, so I ate the only witness."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
