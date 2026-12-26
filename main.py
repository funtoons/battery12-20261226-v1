"""Write the one-line battery excuse to /output/entry.txt."""

import os

LINE = (
    "I quit at 12%: you called 20% 'plenty,' 12% 'fine,' and only go "
    "looking for a charger at my funeral."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
