# MOF–5-FU Loading Analysis

This repository contains data, code, and results to reproduce the analyses in:
*PAPER TITLE (2025)*.

## Data
- `data/ad input.csv` (adsorption input)
- `data/result ad.xlsx` (ML input)

## Code
- `code/AD.py` – runs processed the uptake of 5-FU in different MOFs using GCMC.
- `code/HOA.py` – runs processed data for heat of adsorption measurement.
- `code/SHAP.py` – runs heatmaps and SHAP and saves figures/results.
- `code/ML.py` – evaluates ML models (LR, RF, DT, SVM, k-NN, SGD, CatBoost, XGBoost).

## Results
- adsorption output(`results/result ad.xlsx)
- Adsorption plots (`results/fig3.png`)
- ML plots (`results/fig5.png`)
- Benchmark tables for ML models and best MOF in 5FU adsorption

## How to run
```bash
pip install -r RASPA
python code/AD.py
python code/HOA.py

