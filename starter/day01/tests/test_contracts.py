"""Pytest checks for FlowRecord data contract (Student Skeleton)."""

import pytest
from pydantic import ValidationError

from src.contracts import FlowRecord


def test_valid_flow_passes() -> None:
    record = FlowRecord(
        **{
            "Destination Port": 80,
            "Flow Duration": 1200.0,
            "Total Fwd Packets": 5,
            "Total Backward Packets": 4,
            "Flow Bytes/s": 450.5,
            "Flow Packets/s": 7.5,
            "Label": "BENIGN",
        }
    )
    assert record.label == "BENIGN"


def test_infinity_rejected() -> None:
    # TODO: Assert that Flow Bytes/s = float("inf") raises ValidationError
    pytest.fail("TODO: Implement test_infinity_rejected()")


def test_invalid_label_rejected() -> None:
    # TODO: Assert that Label = "UNKNOWN_ATTACK" raises ValidationError
    pytest.fail("TODO: Implement test_invalid_label_rejected()")
