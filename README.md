# Stroke mortality trends in sub-Saharan Africa (2000–2021)

## Research question

How did age-standardized stroke mortality change across sub-Saharan African countries between 2000 and 2021, and was country-level variation in stroke mortality in 2019 associated with hypertension prevalence?

This project investigates two related but distinct questions: (1) the direction and heterogeneity of national stroke-mortality trends, and (2) the cross-sectional association between stroke mortality and hypertension prevalence in the common observation year 2019. Country-level associations are ecological and must not be interpreted as individual-level or causal effects.

## Data sources

1. **Stroke mortality:** World Health Organization, Global Health Estimates 2021, distributed in a processed country-year series by Our World in Data. The indicator is the estimated age-standardized death rate from stroke, both sexes, per 100,000 people, for 2000–2021. OWID's distribution is the immediate CSV publisher; WHO is the underlying data originator.
   - CSV: <https://ourworldindata.org/grapher/death-rate-from-strokes-who.csv?v=1&csvType=full&useColumnShortNames=false>
   - Metadata: <https://ourworldindata.org/grapher/death-rate-from-strokes-who.metadata.json?v=1&csvType=full&useColumnShortNames=false>
   - WHO documentation: <https://www.who.int/data/global-health-estimates>
2. **Hypertension prevalence:** WHO Global Health Observatory (2026), distributed through Our World in Data. The indicator is age-standardized hypertension prevalence among adults aged 30–79, 1990–2019.
   - CSV: <https://ourworldindata.org/grapher/hypertension-adults-30-79.csv?v=1&csvType=full&useColumnShortNames=false>
   - Metadata: <https://ourworldindata.org/grapher/hypertension-adults-30-79.metadata.json?v=1&csvType=full&useColumnShortNames=false>
   - WHO GHO: <https://www.who.int/data/gho>

The notebook downloads the published OWID CSV exports and their metadata directly. These are WHO-sourced, OWID-processed country-year datasets, not the unprocessed underlying WHO estimation workbooks. The downloaded files are preserved unchanged as the raw inputs to this project, and the analysis transformations are performed in Python. This distinction is disclosed because the assignment prefers original publisher files. If the professor interprets that requirement as requiring the unprocessed WHO workbook rather than a transparent WHO-derived public distribution, the data-acquisition layer must be replaced with the direct WHO files before final submission. The code records SHA-256 checksums and the download timestamp in `data/raw/download_manifest.json`. For exact historical reproduction, retain the downloaded files and manifest used for the submitted analysis.

## Scope and methods

- Sub-Saharan Africa is defined using the UN M49 sub-Saharan Africa country grouping, represented by an explicit ISO3 country-code list in `src/data_processing.py`.
- The time-series analysis uses age-standardized stroke mortality from 2000 to 2021. It reports country coverage, endpoint changes and a paired Wilcoxon signed-rank test comparing 2000 and 2021 among countries with both observations.
- The secondary analysis joins the two indicators by ISO3 country code in 2019 and uses Spearman's rank correlation to assess a monotonic country-level association.
- Missing observations are not imputed. The number of countries available for each analysis is reported.

## Limitations

WHO estimates are modelled from multiple sources and data quality varies across countries. Country-level estimates can conceal within-country inequalities. Age-standardized stroke mortality and age-standardized hypertension prevalence do not describe the same population denominator in every detail. The 2019 correlation is ecological, cross-sectional and potentially confounded; it cannot establish causation. The mortality series ends in 2021 and hypertension prevalence in 2019, so the merged analysis is restricted to 2019.

## Repository structure

```text
.
├── data/
│   ├── raw/                 # downloaded original CSVs, metadata and checksum manifest
│   └── processed/           # generated analysis-ready tables
├── figures/                 # generated figures
├── notebooks/
│   └── main_investigation.ipynb
├── src/
│   └── data_processing.py
├── .gitignore
├── README.md
├── pyproject.toml
└── uv.lock
```

## Reproduction with uv

Install Python 3.11 or newer and [uv](https://docs.astral.sh/uv/).

```bash
git clone <PUBLIC_REPOSITORY_URL>
cd stroke-mortality-project
uv lock
uv sync
uv run jupyter lab
```

Open `notebooks/main_investigation.ipynb` and run all cells from top to bottom. The first data-loading cell downloads the two public CSV datasets and metadata into `data/raw/`. No API key, account or paid service is required. An internet connection is required for the initial download.

Alternatively, run the notebook non-interactively:

```bash
uv run jupyter nbconvert --to notebook --execute notebooks/main_investigation.ipynb --output executed_investigation.ipynb
```

## Version control

```bash
git init
git add .
git commit -m "Initial reproducible stroke mortality investigation"
git branch -M main
git remote add origin https://github.com/<YOUR_USERNAME>/stroke-mortality-project.git
git push -u origin main
```

Replace the repository URL with the actual public repository created by the student. Do not claim publication until the push has succeeded.

## Citation

- World Health Organization. (2024). *Global Health Estimates 2021: Deaths by Cause, Age, Sex, by Country and by Region, 2000–2021*. Geneva: WHO.
- World Health Organization. (2026). *Global Health Observatory data repository*.
- Our World in Data. *Death rate from stroke* and *Prevalence rate of hypertension in adults aged 30–79*. Cite the original WHO sources as well as the OWID distribution pages.

## Project overview

This project investigates the relationship between hypertension and stroke mortality in sub-Saharan Africa using publicly available health data.
The analysis is presented in a Jupyter notebook, covering data preparation, exploratory data analysis, statistical analysis and interpretation of the results.
The project uses `uv` to manage Python dependencies and support reproducibility. The `uv.lock` file records the resolved dependency versions used in the project.
