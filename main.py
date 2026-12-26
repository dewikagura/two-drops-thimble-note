# Two Drops Left: A Thank-You Note for the Thimble of Cold Coffee
# Writes the single passive-aggressive coffee machine note to /output/entry.txt.
import os

ENTRY = (
    "To whoever left two drops in the pot: thank you — your faith that "
    "a thimble of cold coffee would carry my whole morning is the "
    "warmest thing in this kitchen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
