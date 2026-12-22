text = 'Annual review: watering inconsistent, light placement optimistic, two leaves lost to a long weekend; overall rating: survives on spite, needs improvement.'
import os


def main() -> None:
    """Write the judged one-liner to /output/entry.txt and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
