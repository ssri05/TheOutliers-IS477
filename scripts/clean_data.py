"""Stage 3: cleaning. Each operation answers an issue found by assess_quality_raw.py.

Reads : data/gdp.csv, data/unemployment.csv, data/inflation.csv (raw WDI exports)
Writes: data/interim/<dataset>_long.csv   one row per country-year for one indicator
        results/quality/cleaning_log.csv  every operation with row counts and the issue it addresses

Usage: python scripts/clean_data.py
"""
import pandas as pd

from common import COUNTRIES, DATASETS, ID_COLS, INTERIM, QUALITY, YEAR_COLS, YEARS, read_raw, rel

log = []


def record(dataset, step, operation, issue, before, after, detail=""):
    log.append(dict(dataset=dataset, step=step, operation=operation, issue_addressed=issue,
                    rows_before=before, rows_after=after, detail=detail))


def clean(name: str, d: dict) -> pd.DataFrame:
    # 1. The file starts with four non-tabular metadata lines; read_raw skips them and drops the
    #    empty trailing column created by the trailing comma on every line.
    df = read_raw(name)
    record(name, 1, "skip 4 metadata lines; drop empty trailing column",
           "syntactic: export header is not part of the table", len(df), len(df),
           f"{df.shape[1]} columns remain")

    # 2. Keep only the five economies in the research design (the file covers 266 aggregates and countries).
    before = len(df)
    df = df[df["Country Code"].astype(str).str.strip().str.upper().isin(COUNTRIES)].copy()
    record(name, 2, "filter to USA, CAN, GBR, DEU, JPN", "scope: file mixes countries with regional aggregates",
           before, len(df), "ISO codes used, not names")

    # 3. Keep the 2000-2025 window and the identifier columns.
    df = df[ID_COLS + YEAR_COLS].copy()
    record(name, 3, "keep 2000-2025 year columns", "scope: 1960-1999 are outside the study period",
           len(df), len(df), f"{len(YEAR_COLS)} year columns")

    # 4. Standardise key fields and force numeric types.
    df["Country Code"] = df["Country Code"].astype(str).str.strip().str.upper()
    na_before = int(df[YEAR_COLS].isna().sum().sum())
    for y in YEAR_COLS:
        df[y] = pd.to_numeric(df[y], errors="coerce")
    coerced = int(df[YEAR_COLS].isna().sum().sum()) - na_before
    record(name, 4, "strip/upper-case Country Code; coerce year values to numeric",
           "syntactic: guarantee a clean join key and numeric dtype", len(df), len(df),
           f"{coerced} values turned into NaN by coercion")

    # 5. Duplicate check on the future join key.
    dup = int(df.duplicated("Country Code").sum())
    df = df.drop_duplicates("Country Code")
    record(name, 5, "drop duplicate country rows", "consistency: one row per country is required for a one-to-one join",
           len(df) + dup, len(df), f"{dup} duplicates found")

    # 6. Reshape wide -> long so (Country Code, Year) is the key.
    long = df.melt(id_vars=ID_COLS, value_vars=YEAR_COLS, var_name="Year", value_name=d["value"])
    long["Year"] = long["Year"].astype(int)
    long = long.sort_values(["Country Code", "Year"]).reset_index(drop=True)
    record(name, 6, "reshape wide to long (melt)", "structure: years as columns cannot be joined on year",
           len(df), len(long), f"{len(COUNTRIES)} countries x {len(YEARS)} years")

    # 7. Missing values: documented, not imputed.
    miss = long[long[d["value"]].isna()]
    where = ", ".join(f"{c} {y}" for c, y in zip(miss["Country Code"], miss["Year"])) or "none"
    record(name, 7, "keep missing values as NaN (no imputation)",
           "completeness: unpublished observations must not be invented", len(long), len(long),
           f"{len(miss)} missing: {where}")
    return long


def main():
    INTERIM.mkdir(parents=True, exist_ok=True)
    QUALITY.mkdir(parents=True, exist_ok=True)
    for name, d in DATASETS.items():
        out = INTERIM / f"{name}_long.csv"
        clean(name, d).to_csv(out, index=False)
        print(f"wrote {rel(out)}")
    path = QUALITY / "cleaning_log.csv"
    pd.DataFrame(log).to_csv(path, index=False)
    print(f"wrote {rel(path)}  ({len(log)} operations)")


if __name__ == "__main__":
    main()
