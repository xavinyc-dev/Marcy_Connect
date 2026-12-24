"""Example tests. DELETE this file and write tests for your own code.

AI can help you write tests, but you must be able to explain each one:
what it checks, why that matters, and what would make it fail.
Try this: break the code on purpose and confirm the test fails.

Run all tests from the repo root with:  pytest
"""

import pytest

from src.example import find_duplicate_ids, load_rows, parse_amount


# --- SWE-style tests: does a function handle normal, empty and bad input? ---

def test_parse_amount_normal_value():
    # Normal input: dollar sign and comma are removed.
    assert parse_amount("$1,250.50") == 1250.5


def test_parse_amount_blank_returns_none():
    # Edge case: a blank cell should not crash the program.
    assert parse_amount("   ") is None


def test_parse_amount_rejects_text():
    # Bad input: text that isn't money should raise an error, not return a wrong number.
    with pytest.raises(ValueError):
        parse_amount("twelve dollars")


# --- DA-style tests: is the data what we expect? ---

SAMPLE = "data/raw/sample_data.csv"


def test_sample_data_has_expected_columns():
    # If a column is renamed or missing, every later step would break.
    rows = load_rows(SAMPLE)
    assert set(rows[0].keys()) == {"id", "cohort", "amount"}


def test_sample_data_has_no_duplicate_ids():
    # Duplicate IDs would double-count people in every total.
    rows = load_rows(SAMPLE)
    assert find_duplicate_ids(rows) == set()


def test_total_matches_hand_check():
    # Hand-checked answer: 1250.50 + 300 + 75.25 = 1625.75 (the blank row counts as 0).
    rows = load_rows(SAMPLE)
    total = sum(parse_amount(r["amount"]) or 0 for r in rows)
    assert total == pytest.approx(1625.75)
