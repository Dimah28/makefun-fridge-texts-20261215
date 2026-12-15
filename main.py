"""Write the fridge's 3am text message to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "You only visit at 3am, eat cheese standing over the sink, and leave my light "
    "in my face. At least pretend we're in a relationship."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
