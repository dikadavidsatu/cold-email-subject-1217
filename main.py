"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [Name], [trigger: hiring/launch] — how [known peer] "
    "cut [metric] [%] in [days]?\n"
    "Example: Maya, Northwind's hiring 12 AEs — how Ramp "
    "cut ramp time 31% in 90 days?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
