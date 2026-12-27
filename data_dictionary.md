# CIC-IDS2017 Data Dictionary (Key Day 1 Fields)

| Column | Type | Notes / Known Gotchas |
| :--- | :--- | :--- |
| `Flow Duration` | int/float | Duration of flow in microseconds. Must be `>= 0`. |
| `Total Fwd Packets` | int | Total packets in forward direction (`>= 0`). |
| `Total Backward Packets` | int | Total packets in backward direction (`>= 0`). |
| `Flow Bytes/s` | float | **Gotcha:** Contains `Infinity` and `NaN` in raw exports! |
| `Flow Packets/s` | float | **Gotcha:** Contains `Infinity` and `NaN` in raw exports! |
| `Fwd Header Length` | int | **Gotcha:** Appears twice in raw CIC-IDS2017 CSVs (`.1` suffix). |
| `Source IP` / `Destination IP` | str | **Leakage risk:** Identifies the lab attacker (`205.174.165.73`). Exclude from ML features! |
| `Timestamp` | str | Used **only** for time-based splitting, **not** as an ML feature. |
| `Label` | str | `BENIGN`, `FTP-Patator`, `SSH-Patator` (on Tuesday). |

### Published Attack Schedule (Tuesday, July 4, 2017)
* **FTP-Patator:** 09:20 – 10:20
* **SSH-Patator:** 14:00 – 15:00
