#!/usr/bin/env python3
"""Write a one-line excuse for being late to output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry I'm late — the cat napped on my only clean shirt, "
    "and while I changed, my toddler put my left shoe in the washing machine."
)


def main() -> None:
    output_path = Path(__file__).resolve().parent / "output" / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"chars: {len(LINE)}")


if __name__ == "__main__":
    main()
