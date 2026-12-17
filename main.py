"""Write one funny, realistic 2030 prediction to /output/entry.txt."""

import os

LINE = (
    "In 2030, my fridge will order the oat milk, judge my 2 a.m. cheese, "
    "and still ask if I am sure before unlocking dessert."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
