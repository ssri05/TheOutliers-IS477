"""Stage 5: post-integration data quality assessment of data/cleaned_data.csv.

Same four dimensions as the pre-integration assessment, plus evidence that the join
itself worked (no value changed, no key lost or duplicated, cross-source relationships
behave as economics predicts). Output: results/quality/quality_post_integration.csv

Usage: python scripts/assess_quality_integrated.py
"""
import json

import numpy as np
import pandas as pd

from common import (COUNTRIES, DATA, DATASETS, PROVENANCE, QUALITY, RECESSION_YEARS, VALUE_COLS, YEARS,
                    read_header, read_raw, rel)
from assess_quality_raw import PLAUSIBLE

rows = []


def add(dimension, check, result, expectation, status, note=""):
    rows.append(dict(dimension=dimension, dataset="integrated", check=check, result=result,
                     expectation=expectation, status=status, note=note))


def main():
    df = pd.read_csv(DATA / "cleaned_data.csv")
    n_expected = len(COUNTRIES) * len(YEARS)

    # ---- Accuracy -----------------------------------------------------------
    # Fidelity: every integrated value must equal the value in its source file.
    mismatches = 0
    for name, d in DATASETS.items():
        src = read_raw(name)
        src = src[src["Country Code"].isin(COUNTRIES)].set_index("Country Code")
        for _, r in df.iterrows():
            a, b = r[d["value"]], pd.to_numeric(src.loc[r["Country_Code"], str(int(r["Year"]))], errors="coerce")
            if not (pd.isna(a) and pd.isna(b)) and not np.isclose(a, b, rtol=0, atol=1e-9):
                mismatches += 1
    add("accuracy", "fidelity: integrated values equal the raw source values (all cells, all 3 sources)",
        f"{mismatches} mismatches of {n_expected * 3} cells", "0", "PASS" if mismatches == 0 else "WARN")
    for name, d in DATASETS.items():
        lo, hi = PLAUSIBLE[name]
        v = df[d["value"]]
        add("accuracy", f"semantic: {d['value']} inside plausible range [{lo}, {hi}] %",
            f"min {v.min():.2f}, max {v.max():.2f}", f"within [{lo}, {hi}]",
            "PASS" if v.min() >= lo and v.max() <= hi else "WARN")
    g = df.pivot(index="Year", columns="Country_Code", values="GDP_Growth")
    neg = {y: bool((g.loc[y] < 0).all()) for y in RECESSION_YEARS}
    add("accuracy", "external: all five economies contract in 2009 and 2020",
        ", ".join(f"{y}: {'yes' if v else 'no'}" for y, v in neg.items()), "yes", "PASS" if all(neg.values()) else "WARN")
    # Cross-source plausibility: Okun's law predicts a negative link between GDP growth and the change in unemployment.
    okun = {}
    for c, s in df.sort_values("Year").groupby("Country_Code"):
        s = s.assign(dU=s["Unemployment"].diff()).dropna(subset=["dU", "GDP_Growth"])
        okun[c] = float(s["GDP_Growth"].corr(s["dU"]))
    neg_all = all(v < 0 for v in okun.values())
    add("accuracy", "cross-source: corr(GDP growth, change in unemployment) < 0 in each country (Okun's law)",
        ", ".join(f"{c} {v:.2f}" for c, v in okun.items()), "negative for all five",
        "PASS" if neg_all else "WARN",
        "Sign pattern supports that GDP and unemployment rows were aligned to the right country-year."
        if neg_all else "At least one country is not negative; alignment still verified by the fidelity check.")

    # ---- Completeness -------------------------------------------------------
    add("completeness", "country-year rows present", f"{len(df)} of {n_expected}", str(n_expected),
        "PASS" if len(df) == n_expected else "WARN")
    miss = df[VALUE_COLS].isna().sum()
    where = ", ".join(f"{r.Country_Code} {r.Year} ({c})" for c in VALUE_COLS for r in df[df[c].isna()].itertuples())
    add("completeness", "missing indicator values", f"{int(miss.sum())} of {n_expected * 3}: " +
        ", ".join(f"{c} {int(m)}" for c, m in miss.items()), "0", "PASS" if miss.sum() == 0 else "WARN",
        f"Missing: {where}. Not imputed; analysis scripts drop it pairwise." if where else "")
    log = json.loads((PROVENANCE / "integration_log.json").read_text())
    unmatched = sum(s.get("left_only", 0) + s.get("right_only", 0) for s in log["steps"])
    add("completeness", "join match rate (keys present in all three sources)", f"{n_expected - unmatched} of {n_expected}",
        "all keys match", "PASS" if unmatched == 0 else "WARN")

    # ---- Timeliness ---------------------------------------------------------
    vint = {read_header(d["file"]).get("Last Updated Date") for d in DATASETS.values()}
    add("timeliness", "source vintage of the three inputs", ", ".join(sorted(vint)), "one shared date",
        "PASS" if len(vint) == 1 else "WARN")
    latest = df.dropna(subset=VALUE_COLS).groupby("Country_Code")["Year"].max()
    lag = {c: int(y) for c, y in latest.items() if y < max(YEARS)}
    add("timeliness", "latest year with all three indicators, per country",
        ", ".join(f"{c} {int(y)}" for c, y in latest.items()), "2025 for all",
        "PASS" if not lag else "WARN", "" if not lag else "Complete-case coverage of the integrated table ends earlier for: " +
        ", ".join(f"{c} ({y})" for c, y in lag.items()))
    add("timeliness", "temporal coverage of integrated table", f"{df['Year'].min()}-{df['Year'].max()}",
        "2000-2025", "PASS" if (df["Year"].min(), df["Year"].max()) == (2000, 2025) else "WARN")

    # ---- Consistency --------------------------------------------------------
    dup = int(df.duplicated(["Country_Code", "Year"]).sum())
    add("consistency", "duplicate (Country_Code, Year) keys", f"{dup}", "0", "PASS" if dup == 0 else "WARN")
    one_name = bool((df.groupby("Country_Code")["Country"].nunique() == 1).all())
    add("consistency", "each Country_Code maps to exactly one Country name", "yes" if one_name else "no", "yes",
        "PASS" if one_name else "WARN")
    contiguous = all(sorted(s["Year"]) == YEARS for _, s in df.groupby("Country_Code"))
    add("consistency", "every country has every year 2000-2025 exactly once", "yes" if contiguous else "no", "yes",
        "PASS" if contiguous else "WARN")
    numeric = all(pd.api.types.is_float_dtype(df[c]) for c in VALUE_COLS) and pd.api.types.is_integer_dtype(df["Year"])
    add("consistency", "dtypes: Year integer, indicators float", "yes" if numeric else "no", "yes",
        "PASS" if numeric else "WARN")

    out = pd.DataFrame(rows)
    QUALITY.mkdir(parents=True, exist_ok=True)
    path = QUALITY / "quality_post_integration.csv"
    out.to_csv(path, index=False)
    print(f"wrote {rel(path)}  ({len(out)} checks)")
    print(out.groupby(["dimension", "status"]).size().unstack(fill_value=0).to_string())
    for _, r in out[out.status == "WARN"].iterrows():
        print(f"WARN {r.check}: {r.result}  {r.note}")


if __name__ == "__main__":
    main()
