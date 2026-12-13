# 5-FU adsorption in metal-organic frameworks: GCMC and machine learning

Research data and selected analysis scripts associated with the manuscript by Atieh Akbari and Saeid Yeganegi.

## Scope
This archive starts from processed descriptors and GCMC-simulated loading values for 1,197 MOFs. The 1,196-MOF sensitivity dataset excludes APUPEH. Raw CoRE-MOF records, initial screening inputs, molecular simulation input files, trained models, and internal logs are not included. This is not a complete GCMC reproduction package.

## Contents
- `data/processed`: final dataset and metadata (Loading in mg/g).
- `data/splits`: structural grouping and train/test and CV assignments.
- `data/sensitivity_1196`: reduced dataset and assignments.
- `src`: selected original Python analysis scripts.
- `outputs/tables`: archived hyperparameter search results for both datasets.
- `publication_tables`: archived numerical analysis outputs; filenames are internal analysis identifiers, not necessarily final Supporting Information table numbers.
- `requirements.txt`: supplied environment snapshot, converted to UTF-8.

## Usage and limitations
Use Python 3.12 and install the recorded dependencies with `python -m pip install -r requirements.txt`. Run scripts from the repository root. Start with steps 04, 05, 07 and 08_09 as appropriate; step 10 precedes 10a, step 11 precedes 12 and 13, and 13a precedes 13b and 13c. Step 14 uses both CV branches. Subsequent scripts consume generated outputs and manifests. Some scripts enforce hashes and original absolute paths in manifests; these may require regeneration or path adaptation on another computer. Archived tuning tables are reference outputs, not a substitute for all generated manifests. Run in a separate working copy to avoid overwriting archived results. Full end-to-end execution and dependency installation have not been tested for this release.

## Citation and reuse
Manuscript citation and DOI will be added when available. No new license is granted by this archive. Authors should confirm rights to redistribute derived database descriptors and agree on reuse terms before public release.
