"""Mom Just Learned to Text: The One-Liner — make.fun entry.

Writes the single entry line to /output/entry.txt.
"""

import os

# Revised: put her in the family group chat she didn't know she was
# joining — "WHY IS EVERYONE HERE??" — so the favorite-child text
# meant for one kid lands in front of all of them, and she sails on
# to Sunday dinner anyway, signing off like a letter.
LINE = (
    "HI HONEY IT'S MOM WHY IS EVERYONE HERE?? THE 'YOU'RE MY "
    "FAVORITE' WAS FOR YOUR SISTER. DINNER SUNDAY? LOVE, MOM"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
