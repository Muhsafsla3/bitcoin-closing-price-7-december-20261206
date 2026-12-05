"""Bitcoin closing price prediction for 7 December."""

import os

ENTRY = (
    "Bitcoin closes 7 December at $47,250: after the 14% flush to $44,676, "
    "forced sellers are spent, dip buyers defend $44,000, and short "
    "covering lifts the relief bounce into that level."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
