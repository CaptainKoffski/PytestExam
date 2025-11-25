from pathlib import Path


def count_lines(file_path: str | Path) -> int:
    p = Path(file_path)
    with p.open("r", encoding="utf-8") as f:
        return sum(1 for _ in f)
