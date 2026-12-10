#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

Entry for make.fun's "The Robots Moved In: One-Line Joke Contest".
Writes exactly one joke line (1-240 chars, a single line) to /output/entry.txt.
"""

import os

JOKE = "My robot vacuum sighs whenever it reaches my side of the bed, as if it's the one who has to live with me, and honestly, it's not wrong."


def main() -> None:
    if not 1 <= len(JOKE) <= 240:
        raise SystemExit(f"joke must be 1-240 chars, got {len(JOKE)}")
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be exactly one line")
    if not JOKE.strip():
        raise SystemExit("joke must not be only whitespace")

    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must hold exactly the joke line, nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
