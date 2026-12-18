LINE = "At midnight, the cold butter watches me eat shredded cheese like popcorn."


def validate_line(line: str) -> str:
    """Ensure the one-liner is single-line and within 12-14 words."""
    cleaned = line.strip()
    if not cleaned or "\n" in cleaned:
        raise ValueError("Line must be a single non-empty line.")
    word_count = len(cleaned.split())
    if not 12 <= word_count <= 14:
        raise ValueError(f"Expected 12-14 words, got {word_count}.")
    return cleaned


def main() -> int:
    print(validate_line(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
