#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes one line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a roast of one programming language, the language clear from the
words alone.

The judge weighs, in order: a roast of a named language, the laugh
on first read, freshness (not the oldest joke about that language),
truth to what people who write it recognise, and a tight one line
with the punch packed into the last few words. The jab here is at
the language itself, not at the people who write it.
"""

import os

# 120 characters: inside the 1-160 gate, no trailing newline.
ENTRY = (
    "TypeScript: JavaScript with a hall monitor — it won't stop the "
    "bugs, but it will write you a very stern note about them."
)

# Runner-up: the borrow-checker joke is the oldest Rust joke there
# is, so it loses on freshness whatever its laugh.
ALTERNATES = [
    "Rust's compiler rejected my code, my pull request, and — I'm "
    "fairly sure — my personality. Ten out of ten.",
]


def main() -> None:
    # Gate self-check: fail loudly rather than hand the judge an
    # entry the sealed scorer would refuse (1-160 chars, one line).
    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY:
        raise SystemExit(f"entry fails gate: {len(ENTRY)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)  # outputs must be readable by every user


if __name__ == "__main__":
    main()
