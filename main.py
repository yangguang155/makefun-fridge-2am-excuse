"""Entry for the make.fun bounty "The 2 AM Fridge Excuse".

The fridge, caught empty at 2 AM, does what any loyal appliance would
do: it rats out the freezer. Writes the one-line excuse (8 words,
under the 15-word limit) to entry.txt in the output directory.
"""

import os
from pathlib import Path

# Final line: 8 words (limit under 15), one line, no trailing newline.
EXCUSE = "Ask the freezer. Silent type. Mouth suspiciously full."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
