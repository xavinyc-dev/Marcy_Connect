"""Example code. DELETE this file and write your own in src/.

These two small functions show the kind of code worth testing:
one cleans a single value, one checks a whole data file.
The tests for them are in tests/test_example.py.
"""

import csv
from pathlib import Path


def parse_amount(text):
    """Turn a dollar string like "$1,250.50" into a number (1250.5).

    Returns None for blank values instead of crashing.
    Raises ValueError for text that isn't a dollar amount.
    """
    if text is None or text.strip() == "":
        return None
    cleaned = text.strip().replace("$", "").replace(",", "")
    return float(cleaned)


def load_rows(path):
    """Read a CSV file and return its rows as a list of dictionaries."""
    with Path(path).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def find_duplicate_ids(rows, id_column="id"):
    """Return the IDs that appear more than once."""
    seen, duplicates = set(), set()
    for row in rows:
        row_id = row[id_column]
        if row_id in seen:
            duplicates.add(row_id)
        seen.add(row_id)
    return duplicates
