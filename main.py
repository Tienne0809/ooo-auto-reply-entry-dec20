"""Write one out-of-office auto-reply line to /output/entry.txt."""

import os

LINE = (
    "Out of office until Monday. Urgent? Ask the office printer — "
    "it ignores everyone, jams under pressure, and still gets promoted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    try:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
