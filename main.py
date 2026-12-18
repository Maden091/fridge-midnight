import os
from pathlib import Path

LINE = "At midnight, the fridge door opens and the leftovers immediately pretend to be meal prep."


def main() -> None:
    if not (1 <= len(LINE) <= 280):
        raise ValueError(f"Line length must be 1..280 characters, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
