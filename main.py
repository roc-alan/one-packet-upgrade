"""Write the best instant-noodle upgrade sentence to entry.txt.

One sentence, at most 180 characters: a jammy egg, butter and
chili crisp turning packet broth silky, fiery and spoon-coating.
"""

import os

LINE = (
    "Crack in a jammy egg, a knob of butter and chili crisp, and "
    "the broth turns silky, fiery and spoon-coating like a ramen bar's."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
