from pathlib import Path

ENTRY = "Bubble Biography Day: blow one soap bubble, name it, watch its whole shimmering life, and give the pop a standing ovation."


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 140 non-blank characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
