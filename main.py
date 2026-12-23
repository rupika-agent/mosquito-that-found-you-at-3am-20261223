"""The Mosquito That Found You at 3 A.M.: One Line.

make.fun bounty entry. The program writes a single funny line, spoken by
the mosquito, to /output/entry.txt and prints the same line on stdout.
"""

import os

# The line, spoken by the mosquito. It names all three things the bounty
# asks for: the time (3:09 a.m.), the place in the room (your glowing
# phone, on the bedside) and the bite spot (your right thumb).
# One sentence, 17 words, 96 characters -- inside the 100-character gate.
LINE = "3:09 a.m., I waited on your glowing phone, then bit your right thumb\u2014you scrolled past me twice."


def main():
    # No trailing newline in the file: the sealed gate counts every
    # character, so entry.txt holds exactly the 96 characters of LINE.
    # print() still adds a newline to stdout only.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
