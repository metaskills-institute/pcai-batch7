"""Unit tests for Pydantic FlowRecord data contract (Student Skeleton)."""

from __future__ import annotations

from src.contracts import FlowRecord


def _valid_row() -> dict:
    """Return a known-good flow row matching the Day 1 CSV schema."""
    return {
        "Flow Duration": 2261693.0,
        "Total Fwd Packets": 13,
        "Total Backward Packets": 4,
        "Flow Bytes/s": 37149.12,
        "Flow Packets/s": 127.73,
        "Label": "BENIGN",
    }


def test_valid_flow_record_passes() -> None:
    """Sanity check: a valid row should pass validation."""
    rec = FlowRecord.model_validate(_valid_row())
    assert rec.label == "BENIGN"


def test_rejects_infinity_in_rate_field() -> None:
    # TODO 1: Copy _valid_row(), set "Flow Bytes/s" to math.inf,
    # and assert FlowRecord.model_validate(row) raises ValidationError.
    raise NotImplementedError("TODO: Implement test_rejects_infinity_in_rate_field()")


def test_rejects_unknown_label() -> None:
    # TODO 2: Copy _valid_row(), set "Label" to "UNKNOWN_ATTACK",
    # and assert FlowRecord.model_validate(row) raises ValidationError.
    raise NotImplementedError("TODO: Implement test_rejects_unknown_label()")


def test_rejects_extra_column() -> None:
    # TODO 3: Copy _valid_row(), add an unexpected key like "Unexpected Column": 123,
    # and assert FlowRecord.model_validate(row) raises ValidationError.
    raise NotImplementedError("TODO: Implement test_rejects_extra_column()")
