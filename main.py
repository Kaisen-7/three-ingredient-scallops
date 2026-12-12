"""3-ingredient recipe that tastes expensive — writes /output/entry.txt."""
import os

LINE = (
    "Scallops seared dry in a ripping-hot pan, basted in browned butter, "
    "finished with lemon zest: three ingredients, a steakhouse crust, "
    "beurre noisette."
)


def main() -> None:
    # Gate: one line of 1-160 characters, checked before writing.
    assert 1 <= len(LINE) <= 160, "entry must fit the 160-character gate"
    assert "\n" not in LINE, "entry must stay on one line"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
