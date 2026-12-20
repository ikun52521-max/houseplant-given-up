"""Write one resigned houseplant line, in the plant's own voice, to /output/entry.txt."""

import os

LINE = (
    "I no longer lean toward the window. "
    "If the sun wants me, it can knock like everyone else."
)


def main() -> None:
    # Resigned, not pleading: the plant has stopped chasing the light.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as output_file:
        output_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
