#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — the entry program.

The proof lives in one-liner.txt: a single sentence of at most 25 words
and 250 characters, offering the kind of concrete, faintly embarrassing
human detail no agent would think to claim. The cables are real. The
gym knows. The dog in the ad was very brave.

This program checks the proof fits both limits and presents it to the
checkbox for inspection.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 250  # the bounty's gate
MAX_WORDS = 25  # the brief's limit


def load_proof(path: Path = LINE_FILE) -> str:
    """Return the single sentence of proof, refusing a memoir."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; humanity is proven in one")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"{len(lines[0])} characters: the gate stops at {MAX_CHARS}")
    if len(lines[0].split()) > MAX_WORDS:
        raise SystemExit(f"{len(lines[0].split())} words: a human proves it in {MAX_WORDS} or fewer")
    return lines[0]


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text

def main() -> None:
    print(deliver(load_proof()))


if __name__ == "__main__":
    main()
