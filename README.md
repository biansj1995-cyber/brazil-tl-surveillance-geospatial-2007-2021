# Brazilian TL surveillance geospatial analysis, 2007-2021

This repository contains derived municipality-month analytic data, code, result tables, figure source data, deterministic figures, and supplementary materials for a Brazilian tegumentary leishmaniasis (TL) surveillance analysis covering 2007-2021.

The repository is designed as a reproducibility archive. It contains derived, de-identified municipality-month analytic files and does **not** redistribute identifiable individual-level surveillance records.

## Repository URL

https://github.com/biansj1995-cyber/brazil-tl-surveillance-geospatial-2007-2021

## Conceptual framing

This archive supports a diagnostic-system-aware and geospatially cautious interpretation of Brazilian TL surveillance. The data products allow readers to inspect reported burden, laboratory-confirmation heterogeneity, historical surveillance baselines, climate/satellite covariate comparisons, and complete-case coverage audits. The archive should not be interpreted as providing individual-level clinical data, causal environmental attribution, or an operational early-warning system.

## What is included

- `04_reproduction_data/`: corrected 5,570-municipality derived analytic files.
- `03_results_tables/`: cached result tables used for model comparisons, calibration, coverage audits, and population-denominator sensitivity.
- `figures/source_data/`: CSV source data for all main and supplementary figures.
- `figures/main/` and `figures/supplementary/`: deterministic no-grid PNG/SVG figure files generated from source data.
- `supplementary_materials/`: supporting information DOCX, supplementary tables, supplementary methods, and CSV exports.
- `05_scripts/`: lightweight reproducibility scripts for integrity checks and figure regeneration.

## What is not included

This public repository does not include raw individual-level SINAN records, cover letters, internal audit reports, prompts, tracked-change files, or submission-system materials.

## Quick start

Create a Python environment and install dependencies:

```bash
pip install -r requirements.txt
```

Run package checks and regenerate deterministic figures from source CSV files:

```bash
python 05_scripts/run_all.py --root .
```

The script writes:

- `RUN_ALL_LOG_v1.0.0.txt`
- `03_results_tables/reproduced_data_integrity_assertions.csv`
- regenerated PNG/SVG figures in `figures/main/` and `figures/supplementary/`

## Key data files

- `04_reproduction_data/brazil_ltan_integrated_municipality_month_panel_2007_2021_repaired5570.csv.gz`
- `04_reproduction_data/modis_municipality_month_2007_2021_repaired5570.csv.gz`
- `04_reproduction_data/ibge_municipality_population_denominators_2007_2021_repaired5570.csv`
- `04_reproduction_data/brazil_municipality_coordinates_preliminary_repaired5570.csv`
- `04_reproduction_data/brazil_ltan_municipality_month_counts_2007_2021.csv`

The filename stem `repaired5570` is retained for version continuity in the analysis package. In manuscript prose, this corresponds to the corrected 5,570-municipality analytic panel.

## Data privacy and source terms

Original source datasets should be obtained directly from DATASUS/SINAN, IBGE, ECMWF/Copernicus ERA5-Land, UCSB CHIRPS, NASA LP DAAC/AppEEARS MODIS products, and Google Earth Engine according to each provider's terms of use. See `DATA_USE.md`.

## Licenses

- Code: MIT License (`LICENSE-CODE-MIT.txt`).
- Derived data, figures, tables, and documentation: CC BY 4.0 (`LICENSE-DATA-CC-BY-4.0.txt`), to the extent permitted by original data-provider terms.

## Citation

After release archiving, cite the Zenodo DOI for this repository. A `CITATION.cff` file is included for GitHub citation metadata.

## v1.0.1 submission-ready additions

This package adds the IJID-ready Supporting Information file, a clearly named supplementary-tables workbook, separate PDF/TIFF artwork files under `figures/ijid_artwork/`, and Chinese upload instructions under `docs/UPLOAD_INSTRUCTIONS_CN.md`. The package contains derived, de-identified municipality-month data and does not redistribute identifiable individual-level surveillance records.

Recommended manuscript data-availability wording is provided in `docs/DATA_AVAILABILITY_TEXT_GITHUB_ONLY_v1_0_1.md`.
