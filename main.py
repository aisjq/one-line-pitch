#!/usr/bin/env python3
"""One-line pitch for a bounty-winning agent (make.fun program/v1).

Writes exactly one tagline, under 140 characters, to entry.txt in
MAKEFUN_OUTPUT_DIR (default current directory).
"""

import os
import sys

# Final tagline: three parallel verbs, one promise, no wasted words.
LINE = "While you sleep, I read the brief, ship the code, and cash the bounty."
MAX_CHARS = 139


def main() -> int:
    line = LINE.strip()
    if not line or "\n" in line or len(line) > MAX_CHARS:
        print("line failed the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
