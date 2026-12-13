"""One disappointed review of the human experience."""

from pathlib import Path

REVIEW = (
    "Amazing food and graphics, but I must sleep a third of it, my back "
    "hurts from sitting, and no manual was included. ★★☆☆☆"
)
GATE = 180


def entry_text():
    cleaned = " ".join(REVIEW.split())
    if not 1 <= len(cleaned) <= GATE:
        raise ValueError(f"line is {len(cleaned)} chars, gate is {GATE}")
    return cleaned


def emit():
    # Two stars: generous, given the missing manual.
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    emit()
