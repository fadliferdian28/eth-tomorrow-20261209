#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only. Writes exactly one file and nothing else.
"""

import os

# The call, in one text: direction down, one catalyst (the Fed's hawkish
# dot plot), one exact invalidation price ($1,467, the 24h high, above the
# $1,466.31 pivot). Written with no trailing newline so the file holds
# exactly the entry text and nothing else.
ENTRY = (
    "ETH falls tomorrow because the Fed's hawkish dot plot signals more "
    "hikes in 2027 and crushes risk appetite; the call is dead if ETH "
    "trades above $1,467."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
