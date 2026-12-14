#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: Mrs Patel's toddler baked my car keys in her toy "
    "oven and wouldn't release them until the timer dinged and they'd 'cooled.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
