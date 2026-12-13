# 5-Fluorouracil Adsorption in Metal–Organic Frameworks: GCMC and Machine Learning

Research data and selected Python scripts accompanying the study by **Atieh Akbari and Saeid Yeganegi**.

## Overview

This study combines grand canonical Monte Carlo (GCMC) simulations and machine learning (ML) to investigate 5-fluorouracil (5-FU) adsorption in metal–organic frameworks (MOFs). Chemical and geometric screening of 14,142 CoRE-MOF structures yielded 1,309 candidates for molecular simulations. Complete computational records were available for 1,197 MOFs.

The ML analysis compares ten regression algorithms using geometric and hybrid descriptor sets, with group-aware data partitioning to reduce information leakage between related structures. Accessible volume (AV) is examined through baseline comparisons, feature ablation and SHAP analysis.

## Main results

Held-out test performance under group-aware splitting (838 training and 359 test structures):

| Model | R² | RMSE (mg/g) | MAE (mg/g) |
| --- | ---: | ---: | ---: |
| Full hybrid SVR | 0.9966 | 43.19 | 31.93 |
| Geometry-only SVR | 0.9963 | 44.95 | 34.40 |

Accessible volume was the dominant predictive descriptor. The simulated adsorption capacities are not experimental measurements and do not establish suitability for drug delivery.

## Repository structure

```text
.
├── data/
│   ├── processed/          # Complete dataset and metadata
│   ├── splits/             # Structural groups and data partitions
│   └── sensitivity_1196/   # Dataset excluding APUPEH and partitions
├── src/                    # Selected Python analysis scripts
├── outputs/tables/         # Archived hyperparameter optimization results
├── publication_tables/     # Archived numerical results
├── requirements.txt       # Recorded Python dependencies
├── SHA256SUMS.txt          # File integrity checksums
└── README.md
```

## Dataset and descriptors

The primary dataset is [`data/processed/5FU_master_dataset.csv`](data/processed/5FU_master_dataset.csv). Each row represents one MOF. `MOF_ID` identifies the structure and `Loading` is the GCMC-simulated 5-FU loading in mg/g.

| Descriptor | Definition |
| --- | --- |
| LCD | Largest cavity diameter |
| PLD | Pore limiting diameter |
| LFPD | Largest free path diameter |
| Density | Framework density |
| ASA | Accessible surface area |
| AV | Accessible volume |
| KH | Henry coefficient |
| Qst | Isosteric heat of adsorption |
| OMS_Metal | Metal identity associated with open metal sites |

The geometry-only descriptor set comprises LCD, PLD, LFPD, Density, ASA and AV. The full hybrid set additionally includes KH, Qst and OMS_Metal. An AV-only linear regression model serves as a baseline. Additional dataset columns are retained for reference; not all are model inputs.

The primary analysis retains all 1,197 structures. A separate sensitivity analysis excludes APUPEH from the training set while retaining the original held-out test set.

## Computational workflow

| Scripts in `src/` | Purpose |
| --- | --- |
| 04, 05, 07 | Exploratory analysis, correlations and metal distribution |
| 08_09 | Structural grouping and leakage-aware partitioning |
| 10, 10a | Baseline models and residual analysis |
| 11, 12, 13 | Model definitions, hyperparameter optimization and repeated cross-validation |
| 13a, 13b, 13c | Outlier sensitivity dataset, optimization and cross-validation |
| 14 | Final training and held-out test evaluation |
| 15, 16 | Feature ablation and high-AV loading analysis |
| 17, 18 | SHAP verification and error sensitivity analysis |
| 19, 20, 21 | Candidate ranking, publication outputs and physical consistency |

Hyperparameters were selected using Optuna on the training data. Repeated 10-fold cross-validation with fixed selected hyperparameters provides internal performance estimates; it is not independent nested cross-validation. The held-out test set is reserved for final evaluation.

## Computational environment

The recorded environment uses Python 3.12. To attempt installation in an isolated environment, run the following from the repository root:

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on Linux/macOS:

```bash
source .venv/bin/activate
```

Then install the recorded dependencies:

```bash
python -m pip install -r requirements.txt
```

The dependency file is an environment snapshot; installation on other platforms has not been verified.

## Using the archived results and scripts

The CSV files in `publication_tables/` and the JSON/CSV files in `outputs/tables/` can be inspected without retraining the models. Internal output filenames do not necessarily correspond to the final Supporting Information table numbers.

For computational reuse, work in a separate copy of the repository. The numbered scripts follow the original analysis stages. Step 10 precedes 10a; steps 12 and 13 use the model definitions in step 11; steps 13a–13c form the sensitivity branch; step 14 consumes outputs from both cross-validation branches. Later analyses depend on generated intermediate files.

Some scripts check input hashes or reference original paths and manifests. Path adaptation and regeneration of intermediate outputs may be necessary. The archived optimization tables alone do not replace all required intermediate files. End-to-end execution of this selected release has not been verified.

## Scope and limitations

This repository starts from processed descriptors and GCMC-simulated loading values. It does not include the complete raw CoRE-MOF database, initial screening inputs, molecular simulation input files, trained model binaries or internal logs. It is a selected research-data and analysis-code archive, not a complete reproduction package for the original molecular simulations.

## Citation and reuse

Please cite the associated manuscript by Atieh Akbari and Saeid Yeganegi when using these materials. Full bibliographic details and the article DOI should be added after publication.

No additional reuse license is granted by this README. Third-party database materials remain subject to their original terms. Redistribution rights and licensing should be confirmed before public release.
