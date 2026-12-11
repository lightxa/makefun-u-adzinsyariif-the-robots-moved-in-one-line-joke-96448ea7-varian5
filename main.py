"""One line joke entry built from small, checked sentence fragments.

The entry is assembled from named pieces instead of being stored as a
single opaque string, so each beat of the joke stays easy to audit:
the setup, the escalation, the rating, and the quoted verdict.
"""

from dataclasses import dataclass, field
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
CHARACTER_LIMIT = 240
EXPECTED_STARS = 2


@dataclass(frozen=True)
class ChoreReview:
    """A household appliance that has started grading the humans."""

    appliance: str
    bold_move: str
    human_chore: str
    stars: int
    verdict: str
    opening_word: str = "Our"
    chart_name: str = "the chore chart"
    review_noun: str = "review"
    extra_notes: tuple[str, ...] = field(default_factory=tuple)

    def rating_phrase(self) -> str:
        """Render the star rating the way a review card would."""
        if self.stars < 1 or self.stars > 5:
            raise ValueError("star rating must sit between one and five")
        return f"{self.stars}-star"

    def setup_clause(self) -> str:
        """First half: the machine promotes itself onto the rota."""
        subject = f"{self.opening_word} {self.appliance}"
        action = f"{self.bold_move} on {self.chart_name}"
        return f"{subject} {action}"

    def judgement_clause(self) -> str:
        """Second half: the machine turns critic of the human."""
        target = f"my {self.human_chore}"
        rating = f"a {self.rating_phrase()} {self.review_noun}"
        return f"then gave {target} {rating}"

    def quoted_verdict(self) -> str:
        """The appliance's own words, kept inside single quotes."""
        cleaned = self.verdict.strip()
        if not cleaned.endswith("."):
            cleaned = cleaned + "."
        return f"'{cleaned}'"

    def compose(self) -> str:
        """Join every fragment into exactly one finished line."""
        pieces = [
            self.setup_clause() + ",",
            self.judgement_clause() + ":",
            self.quoted_verdict(),
        ]
        return " ".join(pieces)


def check_line(line: str) -> str:
    """Validate the finished joke against the competition contract."""
    problems: list[str] = []
    if not line:
        problems.append("entry must not be empty")
    if "\n" in line or "\r" in line:
        problems.append("entry must stay on a single line")
    if len(line) > CHARACTER_LIMIT:
        problems.append(
            f"entry runs {len(line)} characters, limit is {CHARACTER_LIMIT}"
        )
    if line != line.strip():
        problems.append("entry must not carry surrounding whitespace")
    if "  " in line:
        problems.append("entry must not contain double spaces")
    closing_marks = (".", ".'", '."')
    if not line.endswith(closing_marks):
        problems.append("entry should close with a full stop")
    if problems:
        raise ValueError("; ".join(problems))
    return line


def build_review() -> ChoreReview:
    """Describe the vacuum, its ambition, and its harsh verdict."""
    return ChoreReview(
        appliance="robot vacuum",
        bold_move="put itself",
        human_chore="sweeping",
        stars=EXPECTED_STARS,
        verdict="crumbs relocated, not removed",
    )


def build_entry() -> str:
    """Compose the joke and run it through every local check."""
    review = build_review()
    if review.stars != EXPECTED_STARS:
        raise ValueError("the joke depends on a two star rating")
    return check_line(review.compose())


def write_entry(line: str, destination: Path = OUTPUT_PATH) -> Path:
    """Persist the single line, creating the output folder if needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def main() -> None:
    """Build, verify, store, and echo the finished one line joke."""
    entry = build_entry()
    written_to = write_entry(entry)
    print(entry)
    print(f"characters: {len(entry)} of {CHARACTER_LIMIT}")
    print(f"written to: {written_to}")


if __name__ == "__main__":
    main()
