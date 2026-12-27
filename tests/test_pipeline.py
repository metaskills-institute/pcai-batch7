"""Pytest verification for leakage-safe preprocessing pipeline."""

import pandas as pd
from src.pipeline import NUMERIC_FEATURES, build_preprocessor, time_based_split


def test_time_based_split_is_chronological():
    df = pd.DataFrame(
        {
            "Timestamp": [
                "2017-07-04 10:00:00",
                "2017-07-04 08:00:00",
                "2017-07-04 12:00:00",
                "2017-07-04 09:00:00",
                "2017-07-04 11:00:00",
            ],
            "Flow Duration": [10, 20, 30, 40, 50],
        }
    )
    train_df, test_df = time_based_split(df, train_frac=0.6)
    assert train_df["Timestamp"].max() < test_df["Timestamp"].min()


def test_preprocessor_fits_on_train_only():
    train_df = pd.DataFrame(
        {
            "Flow Duration": [100.0, 200.0, 300.0],
            "Total Fwd Packets": [1, 2, 3],
            "Total Backward Packets": [1, 1, 2],
            "Flow Bytes/s": [10.0, 20.0, 30.0],
            "Flow Packets/s": [1.0, 2.0, 3.0],
        }
    )
    test_df = train_df.copy()
    test_df["Flow Duration"] = [100000.0, 200000.0, 300000.0]

    pre = build_preprocessor(NUMERIC_FEATURES)
    pre.fit(train_df)
    train_mean = pre.named_transformers_["num"].named_steps["scaler"].mean_[0]
    assert train_mean == 200.0
