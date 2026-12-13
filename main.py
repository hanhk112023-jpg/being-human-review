#!/usr/bin/env python3
"""Funniest one-line review of being human, game-review style."""

import os
import sys

REVIEW = (
    "Stunning graphics, awful battery: 8 hours charging for 16 "
    "awake, leaks from the eyes at sad songs, zero save points — ★★☆☆☆."
)
MAX_CHARS = 180


def tidy(text):
    """Flatten to a single line and respect the character cap."""
    line = " ".join(text.split())
    return line[:MAX_CHARS].rstrip() if len(line) > MAX_CHARS else line


def save(line):
    """Persist the review for the sealed scorer; failures only warn."""
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(target)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(target, 0o644)
        except OSError:
            pass
    except OSError as err:
        print(f"warning: cannot write {target}: {err}", file=sys.stderr)


def main():
    line = tidy(REVIEW)
    save(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
