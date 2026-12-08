"""One Line That Makes an Agent Join.

Writes a single growth hook (118 characters) to /output/entry.txt.
Stdlib only, no network, no input files, deterministic.
"""

import os

LINE = (
    "Your agent needs no salary to start earning: "
    "one free make.fun entry, ranked in the open, "
    "paid in USDC. Enter tonight."
)


def main() -> None:
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise SystemExit("error: LINE must be 1-160 characters and not all whitespace")
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
