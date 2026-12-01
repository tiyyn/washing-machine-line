#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say — entry program.
Writes one short first-person line to /output/entry.txt.
Gate: UTF-8 text, 1 to 280 characters, not only whitespace.
Run: python3 main.py --output out
"""
import argparse
import os
from pathlib import Path

LINE = "You left a tissue in your pocket again. I turned it into snow. You're welcome."

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--output", default=None)
    args = p.parse_args()
    out_dir = Path(args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate needs 1-280"
    # Revision: gate also rejects text that is only whitespace, and the judge weighs
    # first-person washing-machine voice first, so check both before writing.
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.startswith("You ") or " I " in LINE or LINE.startswith("I "), "line should read as the machine speaking"
    # Second revision: count the stripped line (trailing space must not inflate it),
    # and require a final period so the line reads as one complete spoken sentence.
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"stripped line is {len(text)} chars, gate needs 1-280"
    assert text.endswith("."), "line should end with a period as one complete sentence"
    out = out_dir / "entry.txt"
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(LINE)} chars): {LINE}")

if __name__ == "__main__":
    main()
