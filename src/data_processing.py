"""Download, validate, and prepare WHO-derived stroke and hypertension data."""
from __future__ import annotations

from pathlib import Path
import hashlib
import json
import urllib.request

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

DATASETS = {
    "stroke": {
        "url": "https://ourworldindata.org/grapher/death-rate-from-strokes-who.csv?v=1&csvType=full&useColumnShortNames=false",
        "metadata_url": "https://ourworldindata.org/grapher/death-rate-from-strokes-who.metadata.json?v=1&csvType=full&useColumnShortNames=false",
        "filename": "stroke_mortality.csv",
    },
    "hypertension": {
        "url": "https://ourworldindata.org/grapher/hypertension-adults-30-79.csv?v=1&csvType=full&useColumnShortNames=false",
        "metadata_url": "https://ourworldindata.org/grapher/hypertension-adults-30-79.metadata.json?v=1&csvType=full&useColumnShortNames=false",
        "filename": "hypertension_prevalence.csv",
    },
}

# UN M49 Sub-Saharan Africa sovereign-country ISO3 codes.
SSA_ISO3 = {
    "AGO", "BEN", "BWA", "BFA", "BDI", "CPV", "CMR", "CAF", "TCD",
    "COM", "COD", "COG", "CIV", "DJI", "GNQ", "ERI", "SWZ", "ETH",
    "GAB", "GMB", "GHA", "GIN", "GNB", "KEN", "LSO", "LBR", "MDG",
    "MWI", "MLI", "MRT", "MUS", "MOZ", "NAM", "NER", "NGA", "RWA",
    "STP", "SEN", "SYC", "SLE", "SOM", "ZAF", "SSD", "TZA", "TGO",
    "UGA", "ZMB", "ZWE",
}


def _download(url: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "MScT-data-science-project/1.0 (educational research)"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        destination.write_bytes(response.read())


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download_datasets(force: bool = False) -> dict[str, Path]:
    """Download raw CSVs and metadata; never modify the original downloaded files."""
    downloaded: dict[str, Path] = {}
    manifest: dict[str, dict[str, str]] = {}
    for key, info in DATASETS.items():
        csv_path = RAW_DIR / info["filename"]
        metadata_path = RAW_DIR / f"{key}_metadata.json"
        if force or not csv_path.exists():
            _download(info["url"], csv_path)
        if force or not metadata_path.exists():
            _download(info["metadata_url"], metadata_path)
        downloaded[key] = csv_path
        manifest[key] = {
            "source_url": info["url"],
            "metadata_url": info["metadata_url"],
            "downloaded_file": csv_path.name,
            "sha256": sha256(csv_path),
        }
    manifest["download"] = {"date_utc": pd.Timestamp.utcnow().isoformat()}
    (RAW_DIR / "download_manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    return downloaded


def _value_column(frame: pd.DataFrame, identifier_columns=("Entity", "Code", "Year")) -> str:
    candidates = [column for column in frame.columns if column not in identifier_columns]
    if len(candidates) != 1:
        raise ValueError(
            "Expected exactly one indicator column after Entity, Code and Year; "
            f"found {candidates}. Inspect the source schema before proceeding."
        )
    return candidates[0]


def load_and_validate(path: Path, indicator_name: str) -> pd.DataFrame:
    frame = pd.read_csv(path)
    required = {"Entity", "Code", "Year"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"Missing required identifier columns: {sorted(missing)}")
    value_col = _value_column(frame)
    frame = frame.rename(columns={value_col: indicator_name})
    frame["Year"] = pd.to_numeric(frame["Year"], errors="coerce").astype("Int64")
    frame[indicator_name] = pd.to_numeric(frame[indicator_name], errors="coerce")
    frame["Code"] = frame["Code"].astype("string").str.upper()
    return frame


def prepare_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    paths = download_datasets()
    stroke = load_and_validate(paths["stroke"], "stroke_deaths_per_100k")
    hypertension = load_and_validate(paths["hypertension"], "hypertension_prevalence_pct")

    stroke = stroke.drop_duplicates(subset=["Entity", "Code", "Year"])
    hypertension = hypertension.drop_duplicates(subset=["Entity", "Code", "Year"])

    ssa_stroke = stroke.loc[
        stroke["Code"].isin(SSA_ISO3) & stroke["Year"].between(2000, 2021)
    ].copy()
    ssa_stroke = ssa_stroke.sort_values(["Code", "Year"])

    # Country-level, same-year merge; aggregate OWID entities are excluded by ISO3 filter.
    stroke_2019 = stroke.loc[
        stroke["Code"].isin(SSA_ISO3) & stroke["Year"].eq(2019),
        ["Entity", "Code", "stroke_deaths_per_100k"],
    ]
    hypertension_2019 = hypertension.loc[
        hypertension["Code"].isin(SSA_ISO3) & hypertension["Year"].eq(2019),
        ["Entity", "Code", "hypertension_prevalence_pct"],
    ]
    merged_2019 = stroke_2019.merge(
        hypertension_2019,
        on=["Entity", "Code"],
        how="inner",
        validate="one_to_one",
    ).dropna()

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    ssa_stroke.to_csv(PROCESSED_DIR / "ssa_stroke_mortality.csv", index=False)
    merged_2019.to_csv(PROCESSED_DIR / "ssa_stroke_hypertension_2019.csv", index=False)
    return stroke, ssa_stroke, merged_2019
