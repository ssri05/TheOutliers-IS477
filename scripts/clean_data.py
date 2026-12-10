"""Clean each raw file and reshape it to one row per country and year.

Output: data/interim/<dataset>_long.csv and results/quality/cleaning_log.csv
"""
import pandas as pd

from common import COUNTRIES, DATASETS, INTERIM, RESULTS, YEARS, read_raw, save

log = []

for name, (code, col) in DATASETS.items():
    df = read_raw(name)
    log.append([name, "skip 4 header lines, drop empty last column", len(df), ""])

    df["Country Code"] = df["Country Code"].astype(str).str.strip().str.upper()
    df = df[df["Country Code"].isin(COUNTRIES)]
    log.append([name, "keep the five study countries", len(df), ""])

    dups = int(df.duplicated("Country Code").sum())
    df = df[["Country Name", "Country Code"] + YEARS].drop_duplicates("Country Code")
    log.append([name, "keep 2000-2025, drop duplicate countries", len(df), f"{dups} duplicates"])

    blanks = int(df[YEARS].isna().sum().sum())
    df[YEARS] = df[YEARS].apply(pd.to_numeric, errors="coerce")
    coerced = int(df[YEARS].isna().sum().sum()) - blanks
    log.append([name, "convert values to numbers", len(df), f"{coerced} values failed to convert"])

    long = df.melt(id_vars=["Country Name", "Country Code"], var_name="Year", value_name=col)
    long["Year"] = long["Year"].astype(int)
    long = long.sort_values(["Country Code", "Year"])
    log.append([name, "reshape wide to long", len(long), "5 countries x 26 years"])

    missing = long[long[col].isna()]
    where = ", ".join(f"{c} {y}" for c, y in zip(missing["Country Code"], missing["Year"]))
    log.append([name, "keep missing values blank, no imputation", len(long), where or "none missing"])

    save(long, INTERIM / f"{name}_long.csv")

save(pd.DataFrame(log, columns=["dataset", "operation", "rows_after", "note"]),
     RESULTS / "quality" / "cleaning_log.csv")
