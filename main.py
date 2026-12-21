#!/usr/bin/env python3
"""Write one line to /output/entry.txt (150 characters, cap 160). Deterministic."""
import os
from pathlib import Path
LINE = "Nine winters I've stood in your storms, my pockets still hold wet receipts, and every night I drip on the same hook while you call it 'just a shower.'"
def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
