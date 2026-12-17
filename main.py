import os

LINE = "'Never pay a plumber for a $12 washer,' Dad said; $2,400 later, our plumber sends Dad Christmas cards, not me."


def main():
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise ValueError("entry must be one line of 1 to 140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
