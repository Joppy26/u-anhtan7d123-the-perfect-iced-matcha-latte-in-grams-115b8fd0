# SPDX-License-Identifier: MIT
"""Write the fixed competition entry to /output/entry.txt."""

import os

ENTRY = (
    "Perfect Iced Matcha Latte: Sift 4 g ceremonial matcha into a bowl to "
    "break up clumps. Add 40 g water and whisk briskly in a W motion until "
    "frothy with no lumps. Stir 10 g sugar syrup into 150 g cold milk until "
    "dissolved. Fill a glass with 100 g ice, pour in the sweet milk, then "
    "slowly pour the matcha over the top to layer. Stir before drinking. "
    "Tip: use 75C water, never boiling, so the matcha stays sweet, not bitter."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
