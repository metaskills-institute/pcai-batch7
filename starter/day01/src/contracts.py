"""Pydantic data contracts for CIC-IDS2017 flow batches (Student Skeleton)."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

logger = logging.getLogger(__name__)

# Columns that leak attacker identity or exact schedule — excluded from ML features
LEAKAGE_COLUMNS: tuple[str, ...] = (
    "Flow ID",
    "Source IP",
    "Destination IP",
    "Timestamp",
)


class FlowRecord(BaseModel):
    """Strict validation contract for a single network flow record."""

    model_config = ConfigDict(extra="forbid", populate_by_name=True)

    # TODO 1: Remember: Pydantic accepts float('inf') and float('nan') by default!
    # Pass allow_inf_nan=False on numeric fields that must reject Infinity/NaN.
    flow_duration: float = Field(..., alias="Flow Duration", ge=0)
    total_fwd_packets: int = Field(..., alias="Total Fwd Packets", ge=0)
    total_bwd_packets: int = Field(..., alias="Total Backward Packets", ge=0)
    flow_bytes_per_s: float = Field(..., alias="Flow Bytes/s")
    flow_packets_per_s: float = Field(..., alias="Flow Packets/s")
    label: Literal["BENIGN", "FTP-Patator", "SSH-Patator"] = Field(..., alias="Label")


def validate_batch_csv(csv_path: Path | str) -> tuple[bool, list[str]]:
    """Validate every row in a flow batch CSV against FlowRecord.

    Returns:
        (is_valid, errors): True with empty list if all rows pass;
        False with a list of human-readable error messages otherwise.
    """

    path = Path(csv_path)
    logger.info("Validating batch: %s", path.name)

    # TODO 2:
    # 1. Load csv_path with pandas (pd.read_csv(csv_path))
    # 2. Strip leading/trailing whitespace from column names
    # 3. Validate each row using FlowRecord.model_validate(...)
    # 4. Collect up to 5 sample ValidationError messages if any row fails
    raise NotImplementedError("TODO: Implement validate_batch_csv()")
