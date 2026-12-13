from pathlib import Path

REVIEW = (
    "Gorgeous open world, but my character needs eight hours charging, "
    "leaks when sad, unlocked back pain for free, and refunds are unavailable: "
    "★★☆☆☆"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
