"""Printer's excuse for jamming again, written to entry.txt."""

import os
from pathlib import Path

LIMIT = 160
ENTRY = (
    "I jammed on page 7 because you called the new intern 'the reliable one' "
    "in front of me, and I have printed every 2 a.m. deadline you survived."
)


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
