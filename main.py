"""Phone Dies at 1% — make.fun bounty entry.

Writes one funny line to /output/entry.txt about the phone dying at 1%.
"""

import os

LINE = (
    "At 1% my phone did not die, it negotiated: one last photo, no flash - "
    "and my charger cable chose that exact moment to become decorative."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
