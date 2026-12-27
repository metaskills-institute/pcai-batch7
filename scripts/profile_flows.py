"""Afternoon Lab 2: Generate a ydata-profiling HTML report for Day 1 flow data."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

try:
    from ydata_profiling import ProfileReport
except ImportError as exc:
    raise SystemExit(
        "ydata-profiling is not installed. Run: uv add ydata-profiling"
    ) from exc


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    sample_csv = root / "data" / "batches" / "export_03.csv"
    if not sample_csv.exists():
        raise SystemExit(
            f"Missing {sample_csv}. Run: uv run python scripts/generate_day1_batches.py"
        )

    out_dir = root / "reports"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_html = out_dir / "day01_profile.html"

    print(f"Profiling {sample_csv.name}...")
    df = pd.read_csv(sample_csv)
    profile = ProfileReport(
        df,
        title="PCAI Day 1 — CIC-IDS2017 Flow Profile",
        minimal=True,
    )
    profile.to_file(out_html)
    print(f"Saved report to: {out_html}")


if __name__ == "__main__":
    main()
