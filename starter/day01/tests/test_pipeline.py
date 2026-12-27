"""Pytest checks for time-based split and leakage-safe preprocessing (Student Skeleton)."""

import pandas as pd
import pytest

from src.pipeline import build_preprocessor, time_based_split


def test_time_based_split_preserves_order() -> None:
    df = pd.DataFrame(
        {
            "Timestamp": [3, 1, 4, 2, 5],
            "Flow Duration": [10.0, 20.0, 30.0, 40.0, 50.0],
        }
    )
    train_df, test_df = time_based_split(df, timestamp_col="Timestamp", train_frac=0.6)
    # TODO: Assert len(train_df) == 3, len(test_df) == 2,
    # and max(train_df["Timestamp"]) < min(test_df["Timestamp"]).
    pytest.fail("TODO: Implement test_time_based_split_preserves_order()")


def test_preprocessor_drops_leakage_columns() -> None:
    # TODO: Fit build_preprocessor(["Flow Duration", "Source IP"]) on a small DataFrame
    # and assert the transformed output has only 1 column (Source IP excluded).
    pytest.fail("TODO: Implement test_preprocessor_drops_leakage_columns()")
