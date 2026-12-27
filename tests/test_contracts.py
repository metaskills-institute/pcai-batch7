"""Pytest verification for Day 1 Pydantic flow contract."""

from pathlib import Path
import pandas as pd
import pytest

from src.contracts import validate_batch

BATCH_DIR = Path(__file__).resolve().parent.parent / "data" / "batches"


def test_batches_exist():
    files = sorted(BATCH_DIR.glob("export_*.csv"))
    if not files:
        pytest.skip("Run `python scripts/generate_day1_batches.py` first.")
    assert len(files) == 6


@pytest.mark.parametrize("batch_num", ["01", "02", "06"])
def test_valid_batches_accepted(batch_num):
    path = BATCH_DIR / f"export_{batch_num}.csv"
    if not path.exists():
        pytest.skip(f"{path.name} not generated yet.")
    df = pd.read_csv(path)
    accepted, errors = validate_batch(df)
    assert accepted is True, f"Expected export_{batch_num} to pass, got errors: {errors}"


@pytest.mark.parametrize("batch_num", ["03", "04", "05"])
def test_faulty_batches_rejected(batch_num):
    path = BATCH_DIR / f"export_{batch_num}.csv"
    if not path.exists():
        pytest.skip(f"{path.name} not generated yet.")
    df = pd.read_csv(path)
    accepted, errors = validate_batch(df)
    assert accepted is False, f"Expected export_{batch_num} to be rejected!"
    assert len(errors) > 0
