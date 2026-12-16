import os

LINE = (
    "You can't get up yet: the fitted sheet surrendered its last corner "
    "at 3 a.m., and if you move, we'll both have to look at it and lie "
    "about fixing it today."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
