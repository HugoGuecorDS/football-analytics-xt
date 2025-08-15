# 01-xT — Expected Threat (Football Analytics)

Production-ready scaffold for a full xT project (data → features → model → API → dashboard).  
Comments and docstrings are in **English**. We'll plan in Spanish in chat.

## Features
- Clean Python package under `src/xt_model`
- Reproducible environment via `poetry` or `pip + requirements.txt`
- Scripts for ingestion (CSV or StatsBomb Open JSON), baseline zone stats, and plots
- FastAPI service skeleton (`api/app.py`)
- Tests and GitHub CI (lint + tests)

## Quickstart

### 0) Create and activate a venv (optional but recommended)
```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
```

### 1) Install dependencies
```bash
pip install -r requirements.txt
pre-commit install
```

### 2) Prepare data
- **Option A (CSV)**: put your file at `data/raw/events.csv` and run:
  ```bash
  python scripts/prepare_from_csv.py
  ```
- **Option B (StatsBomb open JSON)**: copy JSONs under `data/raw/events/*.json` (and optional competitions/matches) then:
  ```bash
  python scripts/prepare_from_statsbomb_open.py
  ```

### 3) Baseline zone stats and plot
```bash
python scripts/compute_baseline_xt.py
python scripts/plot_zone_heatmap.py
```

### 4) Run API
```bash
uvicorn api.app:app --reload
```

### 5) Initialize Git and push
```bash
git init
git add .
git commit -m "Initialize 01-xT scaffold"
git branch -M main
git remote add origin <YOUR_REPO_GIT_URL>
git push -u origin main
```

## Project layout
```
01-xT/
  api/
  data/
  notebooks/
  reports/
  scripts/
  src/xt_model/
  tests/
```

## Next steps
- Fill `notebooks/` with your first EDA.
- Implement zone-based xT and probability calibration.
- Add a Streamlit dashboard (optional) under `app/`.
