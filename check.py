"""Self-check runner for PCAI labs."""

import sys
from pathlib import Path
import pandas as pd

from src.contracts import validate_batch


def check_p01():
    batch_dir = Path(__file__).resolve().parent / "data" / "batches"
    if not list(batch_dir.glob("export_*.csv")):
        print("No batches found. Run: uv run python scripts/generate_day1_batches.py")
        sys.exit(1)

    expected = {"01": True, "02": True, "03": False, "04": False, "05": False, "06": True}
    all_ok = True
    for num, should_pass in expected.items():
        df = pd.read_csv(batch_dir / f"export_{num}.csv")
        accepted, _ = validate_batch(df)
        status = "PASS" if accepted == should_pass else "FAIL"
        if status == "FAIL":
            all_ok = False
        print(f"  export_{num}.csv -> accepted={accepted} (expected={should_pass}) [{status}]")

    print("
Overall P01 contract check:", "PASSED" if all_ok else "FAILED")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1].lower() == "p01":
        check_p01()
    else:
        print("Usage: python check.py p01")
