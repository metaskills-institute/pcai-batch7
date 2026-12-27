# Day 1 Lab Roadmap — Pair A & Pair B

> **Good news for Day 1:** Both **Pair A** and **Pair B** run the exact same **P01 engineering warm-up** today so everyone masters the repeatable workflow (`Pydantic` -> `pytest` -> `ydata-profiling` -> `Pipeline` -> `PR`).
> - **Where Pair B differs:** In **Team Activity (framing_card.md)**, fill out Section 1–4 for **your own capstone track**. On Day 2, you'll apply today's exact code pattern to your own dataset!

---

## Quick Checklist

### 1. Setup (Morning)
```powershell
uv sync
uv run python scripts/generate_day1_batches.py
```

### 2. Team Activity — Frame the Problem (`framing_card.md`)
- Copy `starter/day01/framing_card.md` to your workspace and discuss all 4 questions with your partner.
- **No ML jargon needed** — just answer *"Which mistake hurts more?"* in plain English.

### 3. Morning Lab — Data Contract (`src/contracts.py`)
1. Copy `starter/day01/src/contracts.py` -> `src/contracts.py`
2. Complete `# TODO 1` (`allow_inf_nan=False`) and `# TODO 2` (`validate_batch_csv`)
3. Verify:
   ```powershell
   uv run python check.py p01
   ```
   - Expected: `export_01, 02, 06` = `True` | `export_03, 04, 05` = `False`

### 4. Afternoon Lab 1 — Automated Tests (`tests/test_contracts.py`)
1. Copy `starter/day01/tests/test_contracts.py` -> `tests/test_contracts.py`
2. Complete the 3 `# TODO` tests (`math.inf`, unknown label, extra column)
3. Verify:
   ```powershell
   uv run pytest -v
   ```

### 5. Afternoon Lab 2 — Data Profiling (`scripts/profile_flows.py`)
1. Run the provided profiler on your generated batches:
   ```powershell
   uv run python scripts/profile_flows.py
   ```
2. Open `reports/day01_profile.html` in your browser.
3. Write down **3 data issues** you spot (e.g., `Infinity` values, missing cells, duplicate rows/columns).

### 6. Afternoon Lab 3 — Leakage-Safe Pipeline (`src/pipeline.py` & `tests/test_pipeline.py`)
1. Copy `starter/day01/src/pipeline.py` -> `src/pipeline.py`
2. Copy `starter/day01/tests/test_pipeline.py` -> `tests/test_pipeline.py`
3. Complete the `# TODO`s in `time_based_split()` and `build_preprocessor()`
4. Verify:
   ```powershell
   uv run pytest -v
   ```

### 7. Wrap-Up — Snapshot & Open PR
1. Copy `src/`, `tests/`, and `framing_card.md` into `submissions/<your-name>/day01/`
2. Push your branch and open a Pull Request:
   ```powershell
   git checkout -b day01-<your-name>
   git add submissions/<your-name>/day01/
   git commit -m "feat(day01): complete P01 contract, tests, and pipeline"
   git push -u origin day01-<your-name>
   ```
