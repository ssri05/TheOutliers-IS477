"""Settings shared by all workflow scripts."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
INTERIM = DATA / "interim"
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"

COUNTRIES = {"USA": "United States", "CAN": "Canada", "GBR": "United Kingdom",
             "DEU": "Germany", "JPN": "Japan"}
YEARS = [str(y) for y in range(2000, 2026)]

# dataset -> World Bank indicator code and the column name used after integration
DATASETS = {
    "gdp": ("NY.GDP.MKTP.KD.ZG", "GDP_Growth"),
    "unemployment": ("SL.UEM.TOTL.ZS", "Unemployment"),
    "inflation": ("FP.CPI.TOTL.ZG", "Inflation"),
}


def read_raw(name):
    # WDI exports start with 4 metadata lines and end each row with a comma
    df = pd.read_csv(DATA / f"{name}.csv", skiprows=4)
    return df.loc[:, ~df.columns.str.startswith("Unnamed")]


def last_updated(name):
    with open(DATA / f"{name}.csv", encoding="utf-8-sig") as f:
        for line in f:
            if line.startswith('"Last Updated Date"'):
                return line.split(",")[1].strip('"')
    return None


def save(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print("wrote", path.relative_to(ROOT))
