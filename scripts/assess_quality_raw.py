"""Stage 2: pre-integration data quality assessment of the three raw WDI exports.

Covers the four dimensions required by the project: accuracy, completeness,
timeliness and consistency. Output: results/quality/quality_pre_integration.csv
(one row per check: dimension, dataset, check, result, expectation, status, note).

Status values: PASS, WARN (needs a documented decision), INFO (context only).
Usage: python scripts/assess_quality_raw.py
"""
import numpy as np
import pandas as pd

from common import (COUNTRIES, DATASETS, QUALITY, RECESSION_YEARS, YEAR_COLS, read_header, read_raw, rel)

# Plausibility ranges used for the semantic accuracy check (percent units).
PLAUSIBLE = {"gdp": (-30, 30), "unemployment": (0, 30), "inflation": (-5, 50)}

rows = []


def add(dimension, dataset, check, result, expectation, status, note=""):
    rows.append(dict(dimension=dimension, dataset=dataset, check=check, result=result,
                     expectation=expectation, status=status, note=note))


def selected(df):
    return df[df["Country Code"].isin(COUNTRIES)].copy()


def main():
    raw = {n: read_raw(n) for n in DATASETS}
    sel = {n: selected(df) for n, df in raw.items()}
    headers = {n: read_header(d["file"]) for n, d in DATASETS.items()}

    for name, d in DATASETS.items():
        df, s = raw[name], sel[name]
        lo, hi = PLAUSIBLE[name]
        vals = s[YEAR_COLS].apply(pd.to_numeric, errors="coerce")

        # ---- Accuracy ------------------------------------------------------
        bad_syntax = int((s[YEAR_COLS].notna() & vals.isna()).sum().sum())
        add("accuracy", name, "syntactic: year values parse as numbers", f"{bad_syntax} unparsable",
            "0", "PASS" if bad_syntax == 0 else "WARN")
        meta_ok = (s["Indicator Code"] == d["code"]).all() and (s["Indicator Name"] == d["name"]).all()
        add("accuracy", name, "semantic: indicator code and name match the documented indicator",
            f"{d['code']} / {'match' if meta_ok else 'MISMATCH'}", "match", "PASS" if meta_ok else "WARN")
        names_ok = all(s.loc[s["Country Code"] == c, "Country Name"].iloc[0] == n for c, n in COUNTRIES.items())
        add("accuracy", name, "semantic: country code and name pairs agree with ISO 3166-1",
            "all 5 pairs agree" if names_ok else "disagreement", "agree", "PASS" if names_ok else "WARN")
        vmin, vmax = np.nanmin(vals.values), np.nanmax(vals.values)
        in_range = vmin >= lo and vmax <= hi
        add("accuracy", name, f"semantic: values inside plausible range [{lo}, {hi}] %",
            f"min {vmin:.2f}, max {vmax:.2f}", f"within [{lo}, {hi}]", "PASS" if in_range else "WARN")
        z = vals.sub(vals.mean(axis=1), axis=0).div(vals.std(axis=1), axis=0)
        n_out = int((z.abs() > 3).sum().sum())
        add("accuracy", name, "statistical: |z| > 3 within a country's own series", f"{n_out} values",
            "few or none; inspect if > 0", "PASS" if n_out == 0 else "INFO",
            "" if n_out == 0 else "Kept: extreme years are real events, not errors (see README).")
        if name == "gdp":
            neg = {y: bool((vals[str(y)] < 0).all()) for y in RECESSION_YEARS}
            add("accuracy", name, "external: all five economies contract in documented recession years 2009 and 2020",
                ", ".join(f"{y}: {'yes' if v else 'no'}" for y, v in neg.items()), "yes",
                "PASS" if all(neg.values()) else "WARN")

        # ---- Completeness --------------------------------------------------
        have = set(s["Country Code"])
        add("completeness", name, "selected countries present in file", f"{len(have)} of {len(COUNTRIES)}",
            "5 of 5", "PASS" if have == set(COUNTRIES) else "WARN")
        add("completeness", name, "year columns 2000-2025 present", f"{len(YEAR_COLS)} of {len(YEAR_COLS)}"
            if set(YEAR_COLS) <= set(df.columns) else "columns missing", "26 of 26",
            "PASS" if set(YEAR_COLS) <= set(df.columns) else "WARN")
        expected_cells = len(COUNTRIES) * len(YEAR_COLS)
        missing = vals.isna()
        n_miss = int(missing.sum().sum())
        cells = [f"{s['Country Code'].iloc[i]} {YEAR_COLS[j]}" for i, j in zip(*np.where(missing.values))]
        add("completeness", name, "observed country-year cells (2000-2025)",
            f"{expected_cells - n_miss} of {expected_cells} ({100 * (expected_cells - n_miss) / expected_cells:.1f}%)",
            "all observed", "PASS" if n_miss == 0 else "WARN", ("Missing: " + ", ".join(cells)) if cells else "")
        full = df[YEAR_COLS].apply(pd.to_numeric, errors="coerce")
        add("completeness", name, "context: missing share across ALL 266 economies, 2000-2025",
            f"{100 * full.isna().mean().mean():.1f}%", "n/a", "INFO",
            "Selected economies are far more complete than the file as a whole.")

        # ---- Timeliness ----------------------------------------------------
        add("timeliness", name, "source vintage (Last Updated Date in file header)",
            headers[name].get("Last Updated Date", "unknown"), "recent", "INFO")
        latest = {c: int(max(y for y in YEAR_COLS if pd.notna(vals.loc[s["Country Code"] == c, y].iloc[0]))) for c in COUNTRIES}
        behind = {c: y for c, y in latest.items() if y < 2025}
        add("timeliness", name, "latest year with a value, per country",
            ", ".join(f"{c} {y}" for c, y in latest.items()), "2025 for all", "PASS" if not behind else "WARN",
            "" if not behind else "Lagging: " + ", ".join(f"{c} ends {y}" for c, y in behind.items()))
        add("timeliness", name, "update frequency", "annual series, revised by the World Bank periodically",
            "documented", "INFO", "Latest year is typically provisional and may be revised.")

        # ---- Consistency ---------------------------------------------------
        dup = int(s.duplicated("Country Code").sum())
        add("consistency", name, "duplicate country codes among selected economies", f"{dup}", "0",
            "PASS" if dup == 0 else "WARN")
        unit_ok = "%" in d["name"]
        add("consistency", name, "unit: indicator reported in percent", "percent" if unit_ok else "other",
            "percent", "PASS" if unit_ok else "WARN")

    # Cross-dataset consistency (what makes integration feasible)
    codes = {n: set(s["Country Code"]) for n, s in sel.items()}
    add("consistency", "all", "same country codes in all three files", "identical" if len({frozenset(c) for c in codes.values()}) == 1 else "differ",
        "identical", "PASS" if len({frozenset(c) for c in codes.values()}) == 1 else "WARN", "Linkage key part 1: Country Code")
    pairs = {n: {tuple(x) for x in s[["Country Code", "Country Name"]].values} for n, s in sel.items()}
    same_names = len({frozenset(p) for p in pairs.values()}) == 1
    add("consistency", "all", "same country names for each code in all three files", "identical" if same_names else "differ",
        "identical", "PASS" if same_names else "WARN")
    years_same = len({tuple(c for c in df.columns if c.isdigit()) for df in raw.values()}) == 1
    add("consistency", "all", "same year columns (1960-2025) in all three files", "identical" if years_same else "differ",
        "identical", "PASS" if years_same else "WARN", "Linkage key part 2: Year")
    vint = {h.get("Last Updated Date") for h in headers.values()}
    add("consistency", "all", "all three files share one source vintage", ", ".join(sorted(vint)), "one date",
        "PASS" if len(vint) == 1 else "WARN")
    src = {h.get("Data Source") for h in headers.values()}
    add("consistency", "all", "all three files come from the same source database", ", ".join(sorted(src)),
        "one source", "PASS" if len(src) == 1 else "WARN")
    feasible = all(r["status"] != "WARN" for r in rows if r["check"].startswith(("same ", "all three")))
    add("consistency", "all", "integration feasible: shared identifiers (Country Code, Year) with matching domains",
        "yes" if feasible else "no", "yes", "PASS" if feasible else "WARN",
        "Full outer join on (Country Code, Year) is one-to-one by construction.")

    out = pd.DataFrame(rows)
    QUALITY.mkdir(parents=True, exist_ok=True)
    path = QUALITY / "quality_pre_integration.csv"
    out.to_csv(path, index=False)
    print(f"wrote {rel(path)}  ({len(out)} checks)")
    print(out.groupby(["dimension", "status"]).size().unstack(fill_value=0).to_string())
    for _, r in out[out.status == "WARN"].iterrows():
        print(f"WARN [{r.dataset}] {r.check}: {r.result}  {r.note}")


if __name__ == "__main__":
    main()
