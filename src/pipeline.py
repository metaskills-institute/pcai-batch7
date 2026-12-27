"""Leakage-safe preprocessing pipeline and time-based splitter."""

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

NUMERIC_FEATURES = [
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Flow Bytes/s",
    "Flow Packets/s",
]


def time_based_split(df: pd.DataFrame, time_col: str = "Timestamp", train_frac: float = 0.8):
    """Split DataFrame chronologically so future rows never leak into training."""
    sorted_df = df.sort_values(by=time_col).reset_index(drop=True)
    split_idx = int(len(sorted_df) * train_frac)
    train_df = sorted_df.iloc[:split_idx].copy()
    test_df = sorted_df.iloc[split_idx:].copy()
    return train_df, test_df


def build_preprocessor(numeric_cols: list[str] | None = None) -> ColumnTransformer:
    """Build a scikit-learn ColumnTransformer that fits only on training data."""
    cols = numeric_cols or NUMERIC_FEATURES
    numeric_pipe = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    return ColumnTransformer(
        transformers=[("num", numeric_pipe, cols)],
        remainder="drop",
    )
