"""Write a one-line joke about a robot vacuum joining the household."""

from pathlib import Path

JOKE = (
    "Our robot vacuum put itself on the chore chart, then gave my "
    "sweeping a 2-star review: 'crumbs relocated, not removed.'"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
