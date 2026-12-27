"""Leakage-safe preprocessing pipeline for CIC-IDS2017 flows (Student Skeleton)."""

from __future__ import annotations

import logging

import pandas as pd
from sklearn.compose import ColumnTransformer

logger = logging.getLogger(__name__)

def time_based_split(
    df: pd.DataFrame,
    timestamp_col: str = "Timestamp",
    train_frac: float = 0.8,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split flows chronologically so future attacks never leak into training."""
    # TODO 1:
    # 1. Sort df by timestamp_col ascending, then split at int(len(df) * train_frac).
    # 2. Log the split summary with logger.info(...).
    # 3. Return (train_df, test_df).
    raise NotImplementedError("TODO: Implement time_based_split()")

def build_preprocessor(numeric_features: list[str]) -> ColumnTransformer:
    """Build a scikit-learn ColumnTransformer that fits strictly on training data."""
    # TODO 2:
    # 1. Drop any column in LEAKAGE_COLUMNS if accidentally passed in numeric_features.
    #    If any are dropped, log them with logger.warning(...).
    # 2. Log how many safe numeric features remain with logger.info(...).
    # 3. Build a numeric Pipeline:
    #      - SimpleImputer(strategy="median")
    #      - RobustScaler()
    # 4. Wrap it inside a
    # ColumnTransformer(transformers=[("num", num_pipe, safe_cols)], remainder="drop").
    raise NotImplementedError("TODO: Implement build_preprocessor()")
