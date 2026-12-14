"""Bitcoin Next Friday: one number, one reason.

Writes a single-line prediction for Friday Dec 18, 2026 to entry.txt
inside $MAKEFUN_OUTPUT_DIR (falling back to the current directory).
"""

import os

LINE = (
    "$48,420 on Friday Dec 18 — shorts cover into the weekly options "
    "expiry, but thin spot-ETF inflows meet a $50k wall of "
    "break-even sellers capping the bounce."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
