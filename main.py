"""The umbrella's will, left in the stand: a plea not to be returned
to the man who opens it against the wind and blames it for dripping."""

import os

LINE = (
    "I left a will in the stand: if found, do not return me to the man "
    "who opens me against the wind, then blames me for dripping on his neck."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
