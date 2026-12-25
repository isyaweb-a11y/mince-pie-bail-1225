"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one line (<=160 chars) to /output/entry.txt: the family robot's
excuse for eating the last mince pie on Christmas morning.
"""

import os

LINE = (
    "6:04 a.m., Christmas morning. Evidence log: one warm pie, no "
    "footprints, crumbs on my chin, family inbound. I've arrested "
    "myself; bail: one mince pie."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
