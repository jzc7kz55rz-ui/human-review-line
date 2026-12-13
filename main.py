"""A disappointed customer's review of being human."""

import os

ENTRY = "Amazing food and graphics, but I must sleep a third of it, my back hurts from sitting, and no manual was included. ★★☆☆☆"
MAX_CHARS = 180  # the gate accepts 1..180 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
