"""Shared constants and helpers for the TheOutliers workflow scripts.

Every stage script imports this module so the country list, year window, file
locations and raw-file parsing are defined in exactly one place. All paths are
resolved relative to the repository root, so the workflow runs from any
working directory on a fresh clone.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
INTERIM = DATA / "interim"
RESULTS = ROOT / "results"
QUALITY = RESULTS / "quality"
PROVENANCE = RESULTS / "provenance"

COUNTRIES = {  # ISO 3166-1 alpha-3 code -> World Bank country name
    "USA": "United States",
    "CAN": "Canada",
    "GBR": "United Kingdom",
    "DEU": "Germany",
    "JPN": "Japan",
}
YEARS = list(range(2000, 2026))
YEAR_COLS = [str(y) for y in YEARS]
ID_COLS = ["Country Name", "Country Code"]

# short name -> (raw file, value column in the integrated table, World Bank indicator code, indicator name)
DATASETS = {
    "gdp": {
        "file": DATA / "gdp.csv",
        "value": "GDP_Growth",
        "code": "NY.GDP.MKTP.KD.ZG",
        "name": "GDP growth (annual %)",
    },
    "unemployment": {
        "file": DATA / "unemployment.csv",
        "value": "Unemployment",
        "code": "SL.UEM.TOTL.ZS",
        "name": "Unemployment, total (% of total labor force) (modeled ILO estimate)",
    },
    "inflation": {
        "file": DATA / "inflation.csv",
        "value": "Inflation",
        "code": "FP.CPI.TOTL.ZG",
        "name": "Inflation, consumer prices (annual %)",
    },
}
VALUE_COLS = [d["value"] for d in DATASETS.values()]

# Documented recession years used as an external sanity check on GDP growth.
RECESSION_YEARS = [2009, 2020]


def read_header(path: Path) -> dict:
    """Return the two metadata lines that precede the table in a WDI CSV export."""
    meta = {}
    with open(path, encoding="utf-8-sig") as fh:
        for line in fh.read().splitlines()[:4]:
            parts = [p.strip().strip('"') for p in line.split('","')]
            if len(parts) >= 2 and parts[0].strip('"') in ("Data Source", "Last Updated Date"):
                meta[parts[0].strip('"')] = parts[1].strip('",')
    return meta


def read_raw(name: str) -> pd.DataFrame:
    """Read a raw WDI export (four metadata lines, then a wide year-per-column table)."""
    df = pd.read_csv(DATASETS[name]["file"], skiprows=4)
    return df.loc[:, ~df.columns.str.startswith("Unnamed")]


def rel(path: Path) -> str:
    """Repository-relative POSIX path for logs."""
    return path.resolve().relative_to(ROOT).as_posix()
