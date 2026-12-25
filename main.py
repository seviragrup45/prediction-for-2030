#!/usr/bin/env python3
"""Write a one-line 2030 world prediction entry to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_LENGTH = 180

PREDICTION = (
    "In 2030, my parcel locker demands a 4.6 gentleness score to open. "
    "My socks have been in locker 19 since Tuesday."
)


def validate_entry(text: str) -> str:
    """Validate that the entry meets competition constraints."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Prediction must not be empty or whitespace only.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Prediction must be a single line.")
    if len(cleaned) > MAX_LENGTH:
        raise ValueError(
            f"Prediction exceeds {MAX_LENGTH} characters (got {len(cleaned)})."
        )
    # Ensure strict UTF-8 round-trip.
    cleaned.encode("utf-8").decode("utf-8")
    return cleaned


def write_entry(output_path: Path = OUTPUT_PATH) -> str:
    """Validate and write the prediction to output_path as UTF-8."""
    entry = validate_entry(PREDICTION)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry, encoding="utf-8", newline="\n")
    return entry


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
