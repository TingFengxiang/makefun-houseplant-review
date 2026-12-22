"""One-line entry: the houseplant writes a performance review.

Writes the judged line to /output/entry.txt.
"""
import os

FINDINGS = (
    "Annual review: watering inconsistent, light placement optimistic, "
    "two leaves lost to a long weekend; "
)
VERDICT = "overall rating: survives on spite, needs improvement."
LINE = FINDINGS + VERDICT


def emit_entry() -> None:
    """Write LINE to the judged sink and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    emit_entry()
