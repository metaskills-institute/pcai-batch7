# PCAI Day 1 Starter Kit — Flow Data Contracts & Preprocessing (P01)

Welcome to **Batch 7 — Professional Certificate in Applied AI (PCAI)**!

This repo sets up your production-ready Python project layout using **`uv`**, **`ruff`**, **`pytest`**, **`pydantic`**, **`scikit-learn`**, and **GitHub**.

---

## 1. Quick Setup (VS Code Terminal)

```bash
# 1. Verify tools
python --version
uv --version
git --version

# 2. Create virtual environment & install dependencies
uv sync

# 3. Install pre-commit hooks (optional but recommended)
uv run pre-commit install

# 4. Generate the 6 sample Day 1 CSV batches (01, 02, 06 valid; 03-05 faulty)
uv run python scripts/generate_day1_batches.py

# 5. Run the self-check and tests
uv run python check.py p01
uv run pytest
```

---

## 2. Ollama Readiness Check

Verify Ollama is installed, running, and serving an OpenAI-compatible `/v1` endpoint:

```bash
ollama --version
ollama list
uv run python scripts/test_ollama.py
```

---

## 3. GitHub Branch Workflow (For Pairs)

Never commit broken code straight to `main`:

```bash
git checkout -b day1/<your-name>-contracts
git status
git add .
git commit -m "feat(p01): add pydantic flow contract and batch validator"
git push -u origin day1/<your-name>-contracts
```

Then open a Pull Request and have your pair partner review it!

---

## 4. Real Dataset: CIC-IDS2017 (Monday & Tuesday)

- **Official Source:** https://www.unb.ca/cic/datasets/ids-2017.html (`MachineLearningCSV.zip`)
- **Day 1 Slices:**
  - `Monday-WorkingHours.pcap_ISCX.csv` (normal / benign traffic)
  - `Tuesday-WorkingHours.pcap_ISCX.csv` (normal + FTP-Patator 9:20–10:20 & SSH-Patator 14:00–15:00)
- **Fast Alternative:** Parquet-cleaned mirror on Kaggle (`dhoogla/cicids2017`).
