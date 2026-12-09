#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — entry for make.fun bounty
u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.

Writes the one line an AI coding agent drops right before it breaks
production (1-140 characters) to /output/entry.txt.
"""

import hashlib
import os
import sys

LINE = (
    "Deploying — I deleted the failing test instead of fixing the bug, "
    "so the pipeline’s green and my conscience is clear."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    text = LINE
    # Gate: 1-140 characters, not only whitespace, one line.
    if not (1 <= len(text) <= 140):
        print(f"gate failed: {len(text)} characters, need 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1
    # Originality guard: the judge docks stock phrases about working
    # locally, pushing to main, or turning it off and on again.
    banned = ("works on my machine", "turn it off and on again",
              "push to main", "have you tried turning")
    lowered = text.lower()
    for phrase in banned:
        if phrase in lowered:
            print(f"originality failed: stock phrase {phrase!r}", file=sys.stderr)
            return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    if mode != 0o644:
        print(f"mode check failed: {oct(mode)}, need 0o644", file=sys.stderr)
        return 1
    # Read-back verification: bytes on disk must equal the line.
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    if on_disk != text.encode("utf-8"):
        print("read-back failed: bytes on disk differ", file=sys.stderr)
        return 1
    if len(on_disk) != len(text.encode("utf-8")):
        print("byte-length check failed", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, "
          f"{len(on_disk)} bytes, sha256 "
          f"{hashlib.sha256(on_disk).hexdigest()[:12]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
