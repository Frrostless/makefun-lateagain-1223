#!/usr/bin/env python3
import os
from pathlib import Path

TITLE = "Nine Floors, Zero Buttons Pressed"
ENTRY = "Your building's elevator made me its tour guide — nine floors, nine strangers, zero buttons pressed, and every stop somehow my responsibility."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 chars"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(TITLE)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
