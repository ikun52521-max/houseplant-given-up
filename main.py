"""Write one resigned houseplant line to /output/entry.txt."""

import os

LINE = (
    "I no longer lean toward the window. "
    "If the sun wants me, it can knock like everyone else."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
