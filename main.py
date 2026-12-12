"""The 3-Ingredient Home Recipe That Tastes Expensive — writes the entry line to /output/entry.txt."""
import os

LINE = 'Scallops seared dry in a ripping-hot pan, basted in browned butter, finished with lemon zest: three ingredients, a steakhouse crust, beurre noisette.'


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must fit the 160-character gate"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
