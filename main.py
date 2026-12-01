#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes a single original pitch for a 1 kg high-protein pizza to
/output/entry.txt. The pitch is stored in PITCH below so the program
is deterministic: the same text every run.
"""

import os
import stat
from pathlib import Path

# Resolve from this file's location, never from the working directory:
# the grader runs with cwd / and the repo mounted at /bot.
REPO_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

PITCH = (
    "One kilo of pizza, 120 grams of protein — and it eats like pizza. "
    "The base is 200 g Greek yogurt kneaded with 200 g self-raising "
    "flour, rolled thin and brushed with olive oil so it bakes crisp, "
    "not soggy. On top: 150 g passata, 120 g reduced-fat mozzarella "
    "that melts and browns, 180 g shredded chicken breast and spinach. "
    "Twenty minutes in a home oven at 240°C and the whole tray comes "
    "out golden, cheesy and filling — a kilo you can eat in one "
    "sitting and still hit your protein target. No protein powder, no "
    "weird flour, nothing you cannot buy at the supermarket. "
    "Bake it tonight."
)


def main() -> None:
    pitch = PITCH.strip()
    if not (1 <= len(pitch) <= 600):
        raise SystemExit(f"pitch is {len(pitch)} chars, must be 1-600")
    os.umask(0o022)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(pitch + "\n", encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    # Verify what we wrote: readable by every user, in range.
    written = OUTPUT_FILE.read_text(encoding="utf-8").strip()
    assert written == pitch, "entry.txt does not match the pitch"
    assert stat.S_IMODE(OUTPUT_FILE.stat().st_mode) == 0o644
    print(f"wrote {len(pitch)} chars to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
