"""One line from a houseplant that has quietly given up.

Writes the line to entry.txt in MAKEFUN_OUTPUT_DIR when that variable is
set, otherwise to /output/entry.txt, as the bounty format requires.
"""

import os
from pathlib import Path

LINE = (
    "You watered me in March, apologized in June, "
    "and replaced me with plastic in July. I saw."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
