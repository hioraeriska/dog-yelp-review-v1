"""A Dog's One-Line Yelp Review entry.

Writes the winning one-line dog Yelp review to entry.txt.
"""
import os
from pathlib import Path

ENTRY = (
    "A piece of cheese fell at 6:04 p.m. I had it by 6:05. "
    "Five stars. The humans call it the five-second rule. I call it Tuesday."
)

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
