import os

LINE = (
    "Ketan, our ear-tipped porch calico with one whisker bent backwards, "
    "eats breakfast at six houses, then spends the afternoon defending "
    "the seventh neighbour's motorbike seat from its owner."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
