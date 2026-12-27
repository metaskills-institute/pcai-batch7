"""Pydantic v2 data contract for CIC-IDS2017 network flow exports."""

from typing import Literal
import pandas as pd
from pydantic import BaseModel, Field, ValidationError

ALLOWED_LABELS = Literal["BENIGN", "FTP-Patator", "SSH-Patator"]


class NetworkFlowRecord(BaseModel):
    """Single network flow record contract.

    Note: `allow_inf_nan=False` is critical because CIC-IDS2017 rate columns
    contain `Infinity` values that silently pass standard Pydantic float checks.
    """

    flow_duration: float = Field(ge=0, allow_inf_nan=False, alias="Flow Duration")
    total_fwd_packets: int = Field(ge=0, alias="Total Fwd Packets")
    total_backward_packets: int = Field(ge=0, alias="Total Backward Packets")
    flow_bytes_per_s: float = Field(ge=0, allow_inf_nan=False, alias="Flow Bytes/s")
    flow_packets_per_s: float = Field(ge=0, allow_inf_nan=False, alias="Flow Packets/s")
    label: ALLOWED_LABELS = Field(alias="Label")

    model_config = {"populate_by_name": True}


def validate_batch(df: pd.DataFrame, max_error_rate: float = 0.0) -> tuple[bool, list[str]]:
    """Validate an entire DataFrame batch against the NetworkFlowRecord contract.

    Returns (accepted: bool, errors: list[str]).
    """
    required_cols = [
        "Flow Duration",
        "Total Fwd Packets",
        "Total Backward Packets",
        "Flow Bytes/s",
        "Flow Packets/s",
        "Label",
    ]
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        return False, [f"Missing required columns: {missing}"]

    errors: list[str] = []
    for idx, row in enumerate(df.to_dict(orient="records")):
        try:
            NetworkFlowRecord(**row)
        except ValidationError as exc:
            errors.append(f"Row {idx}: {exc.errors()[0]['msg']} ({exc.errors()[0]['loc']})")
            if len(errors) >= 10:
                break

    error_rate = len(errors) / max(len(df), 1)
    accepted = error_rate <= max_error_rate
    return accepted, errors
