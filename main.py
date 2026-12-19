import os
from pathlib import Path

LINE = "At midnight, the cold butter watches me eat shredded cheese like popcorn."


def main() -> None:
    if not LINE.strip() or len(LINE.splitlines()) != 1 or "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single non-empty line.")

    raw_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(raw_output_dir or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    with entry_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
