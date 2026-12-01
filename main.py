#!/usr/bin/env python3
# The Funniest Thing Your Washing Machine Would Say, entry for make.fun.
# This program writes one short line, spoken in the first person by
# the washing machine itself, into the grader's output folder as
# entry.txt. The line is about a tissue left in a pocket, which the
# machine turned into snow. The judge weighs the machine's voice
# first, so the check above keeps only a first-person line.
# Usage: python3 main.py --output out
import argparse
import os
from pathlib import Path

SPOKEN_LINE = "You left a tissue in your pocket again. I turned it into snow. You're welcome."

def check_line(text):
    clean = text.strip()
    if not clean:
        raise SystemExit("line must not be only whitespace")
    if not 1 <= len(clean) <= 280:
        raise SystemExit(f"line is {len(clean)} chars, gate needs 1-280")
    if " I " not in clean and not clean.startswith("I "):
        raise SystemExit("line should read as the machine speaking")
    if not clean.endswith("."):
        raise SystemExit("line should end with a period")
    return clean

def write_entry(target_dir):
    line = check_line(SPOKEN_LINE)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(line)} chars): {line}")
    return target

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=None)
    chosen = parser.parse_args()
    folder = chosen.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(Path(folder))

if __name__ == "__main__":
    main()
