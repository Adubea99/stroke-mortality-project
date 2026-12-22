# Stroke mortality trends in sub-Saharan Africa (2000–2021)

## Research question

How did age-standardized stroke mortality change across sub-Saharan African countries between 2000 and 2021? In 2019, was there a relationship between hypertension prevalence and stroke mortality across these countries?

I look at two things in this project:
1. Whether stroke mortality increased or decreased in each country between 2000 and 2021, and how much the changes differed across countries.
2. Whether countries with higher hypertension prevalence also tended to have higher stroke mortality in 2019. This is the year for which both datasets have observations.
I compare countries, not individuals. Even if I find a relationship between the two indicators, I cannot use it to draw conclusions about individual risk or say that hypertension caused the differences in stroke mortality.

## Data sources

1. **Stroke mortality:** World Health Organization, Global Health Estimates 2021, distributed in a processed country-year series by Our World in Data. The indicator is the estimated age-standardized death rate from stroke, both sexes, per 100,000 people, for 2000–2021. OWID's distribution is the immediate CSV publisher; WHO is the underlying data originator.
   - CSV: <https://ourworldindata.org/grapher/death-rate-from-strokes-who.csv?v=1&csvType=full&useColumnShortNames=false>
   - Metadata: <https://ourworldindata.org/grapher/death-rate-from-strokes-who.metadata.json?v=1&csvType=full&useColumnShortNames=false>
   - WHO documentation: <https://www.who.int/data/global-health-estimates>
2. **Hypertension prevalence:** WHO Global Health Observatory (2026), distributed through Our World in Data. The indicator is age-standardized hypertension prevalence among adults aged 30–79, 1990–2019.
   - CSV: <https://ourworldindata.org/grapher/hypertension-adults-30-79.csv?v=1&csvType=full&useColumnShortNames=false>
   - Metadata: <https://ourworldindata.org/grapher/hypertension-adults-30-79.metadata.json?v=1&csvType=full&useColumnShortNames=false>
   - WHO GHO: <https://www.who.int/data/gho>

The notebook downloads the CSV files and their metadata directly from Our World in Data (OWID). The original estimates come from WHO, but OWID processes and organizes them by country and year. The downloaded files are not the original WHO workbooks.

I keep the downloaded files unchanged and use Python to prepare the data for analysis. The code also records the download date and time and a SHA-256 checksum for each file. The checksums help me check whether the files have changed. I save this information in data/raw/download_manifest.json.

## Scope and methods

- I use the UN M49 grouping to define which countries are in sub-Saharan Africa. The list of three-letter ISO country codes is in`src/data_processing.py`.
- For the trend analysis, I look at age-standardized stroke mortality from 2000 to 2021. I report how many countries have data and calculate the change between 2000 and 2021 for each country with data for both years. I use the paired Wilcoxon signed-rank test to check for a general change across these countries.
- For the 2019 analysis, I combine the two datasets using the three-letter ISO country codes. I use Spearman's rank correlation to see whether countries with higher hypertension prevalence also tend to have higher or lower stroke mortality.
- I leave missing values as they are and report how many countries I can include in each analysis.

## Limitations

WHO uses statistical models and data from several sources to estimate stroke mortality and hypertension prevalence. The quality of the data varies across countries. Country-level estimates can also hide differences between groups of people within the same country.

Both indicators are age-standardized, but they do not cover exactly the same population. The hypertension indicator covers adults aged 30–79, while the stroke mortality indicator covers a different age range.

The 2019 analysis compares countries at one point in time. Other factors may influence the relationship between hypertension prevalence and stroke mortality. I cannot use this correlation to say that hypertension caused the differences in stroke mortality between countries.

The stroke mortality data ends in 2021, while the hypertension data ends in 2019. I use 2019 for the correlation analysis because it is the latest year with data available in both datasets.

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

## Citation

- World Health Organization. (2024). *Global Health Estimates 2021: Deaths by Cause, Age, Sex, by Country and by Region, 2000–2021*. Geneva: WHO.
- World Health Organization. (2026). *Global Health Observatory data repository*.
- Our World in Data. *Death rate from stroke* and *Prevalence rate of hypertension in adults aged 30–79*. 

## Project overview
In this project, I investigate the relationship between hypertension and stroke mortality in sub-Saharan Africa using publicly available health data.

I use a Jupyter notebook to prepare the data, explore trends, perform statistical analysis and explain the results.

I use uv to manage the Python packages needed for this project. The uv.lock file records the exact versions of these packages so that someone else can reproduce my analysis using the same environment.