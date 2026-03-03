import csv
from typing import Iterator


def read_files(file_paths: list[str]) -> list[dict]:
    rows = []
    for path in file_paths:
        rows.extend(_read_csv(path))
    return rows


def _read_csv(path: str) -> Iterator[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            yield row