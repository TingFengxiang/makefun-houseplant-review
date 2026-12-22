"""Write the houseplant's annual review and echo it to stdout."""

from pathlib import Path

ENTRY_PATH = Path("/output") / "entry.txt"

OBSERVATIONS = (
    "watering inconsistent",
    "light placement optimistic",
    "two leaves lost to a long weekend",
)
RATING = "survives on spite"
RECOMMENDATION = "needs improvement"


def compose_review() -> str:
    """Join the observations and assessment into a single sentence."""
    details = ", ".join(OBSERVATIONS)
    assessment = f"overall rating: {RATING}, {RECOMMENDATION}."
    return f"Annual review: {details}; {assessment}"


def write_entry(destination: Path, review: str) -> None:
    """Replace the entry with one newline-terminated UTF-8 line."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(review + "\n", encoding="utf-8")


def main() -> None:
    review = compose_review()
    write_entry(ENTRY_PATH, review)
    print(review)


if __name__ == "__main__":
    main()
