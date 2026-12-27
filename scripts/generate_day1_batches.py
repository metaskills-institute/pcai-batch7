"""Generate 6 synthetic CIC-IDS2017-format CSV exports (2,000 rows each) for Day 1 lab.

Expected contract results:
  - export_01.csv, export_02.csv, export_06.csv -> ACCEPTED
  - export_03.csv -> REJECTED (contains Infinity in Flow Bytes/s)
  - export_04.csv -> REJECTED (contains negative Flow Duration)
  - export_05.csv -> REJECTED (contains invalid Label value)
"""

from pathlib import Path
import numpy as np
import pandas as pd

OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "batches"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def make_clean_batch(seed: int, n_rows: int = 2000) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    labels = rng.choice(["BENIGN", "FTP-Patator", "SSH-Patator"], size=n_rows, p=[0.85, 0.08, 0.07])
    return pd.DataFrame(
        {
            "Flow Duration": rng.integers(10, 5_000_000, size=n_rows).astype(float),
            "Total Fwd Packets": rng.integers(1, 50, size=n_rows),
            "Total Backward Packets": rng.integers(0, 50, size=n_rows),
            "Flow Bytes/s": np.round(rng.uniform(50.0, 50000.0, size=n_rows), 2),
            "Flow Packets/s": np.round(rng.uniform(0.5, 500.0, size=n_rows), 2),
            "Label": labels,
        }
    )


def main():
    for num in ["01", "02", "03", "04", "05", "06"]:
        df = make_clean_batch(seed=100 + int(num))
        if num == "03":
            df.loc[42, "Flow Bytes/s"] = np.inf
        elif num == "04":
            df.loc[15, "Flow Duration"] = -120.0
        elif num == "05":
            df.loc[88, "Label"] = "UNKNOWN_CORRUPT"

        out_path = OUT_DIR / f"export_{num}.csv"
        df.to_csv(out_path, index=False)
        print(f"Wrote {out_path} ({len(df)} rows)")


if __name__ == "__main__":
    main()
