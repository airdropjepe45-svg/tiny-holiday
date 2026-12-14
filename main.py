from pathlib import Path

ENTRY = "Sink Regatta Day: fold a receipt boat, sail it in the sink, cheer when it sinks—some voyages count because they left."


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 140 non-blank characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
