import os

LINE = (
    "Tiny-Lights Night: turn off the big light, string up one little "
    "glow, and toast the coziest corner of your home."
)
LIMIT = 140


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
