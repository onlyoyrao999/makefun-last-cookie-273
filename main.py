"""Write a funny one-line excuse for eating the last Christmas cookie."""

import os

LINE = (
    "The reindeer dared me and the elf double-dared me, so I ate "
    "the last Christmas cookie — I refuse to lose to livestock."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
