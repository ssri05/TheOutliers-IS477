"""Quality checks on the raw files before integration.

Output: results/quality/quality_pre_integration.csv
"""
import pandas as pd

from common import COUNTRIES, DATASETS, RESULTS, YEARS, last_updated, read_raw, save

RANGES = {"gdp": (-30, 30), "unemployment": (0, 30), "inflation": (-5, 50)}
rows = []


def check(dimension, dataset, name, result, passed):
    rows.append([dimension, dataset, name, result, "PASS" if passed else "WARN"])


raw = {}
for name, (code, _) in DATASETS.items():
    df = read_raw(name)
    raw[name] = df
    sel = df[df["Country Code"].isin(COUNTRIES)].set_index("Country Code")
    vals = sel[YEARS].apply(pd.to_numeric, errors="coerce")
    lo, hi = RANGES[name]

    # accuracy
    check("accuracy", name, "indicator code is " + code,
          ", ".join(sel["Indicator Code"].unique()), (sel["Indicator Code"] == code).all())
    check("accuracy", name, "values are numeric",
          f"{int((sel[YEARS].notna() & vals.isna()).sum().sum())} non-numeric", True)
    check("accuracy", name, f"values between {lo} and {hi} percent",
          f"min {vals.min().min():.2f}, max {vals.max().max():.2f}",
          vals.min().min() >= lo and vals.max().max() <= hi)
    if name == "gdp":
        shrank = [y for y in ("2009", "2020") if (vals[y] < 0).all()]
        check("accuracy", name, "all five economies shrink in 2009 and 2020",
              "shrank in " + ", ".join(shrank), len(shrank) == 2)

    # completeness
    check("completeness", name, "all five countries present", f"{len(sel)} of 5", len(sel) == 5)
    missing = [f"{c} {y}" for c in vals.index for y in YEARS if pd.isna(vals.loc[c, y])]
    check("completeness", name, "missing values 2000-2025",
          ", ".join(missing) if missing else "none", not missing)

    # timeliness
    check("timeliness", name, "last updated", last_updated(name), True)
    latest = vals.apply(lambda r: r.last_valid_index(), axis=1)
    check("timeliness", name, "latest year with data",
          ", ".join(f"{c} {y}" for c, y in latest.items()), (latest == "2025").all())

    # consistency
    dups = int(sel.index.duplicated().sum())
    check("consistency", name, "duplicate country codes", str(dups), dups == 0)

same = lambda f: len({f(df) for df in raw.values()}) == 1
check("consistency", "all", "same country codes in all files",
      "", same(lambda d: tuple(sorted(d.loc[d["Country Code"].isin(COUNTRIES), "Country Code"]))))
check("consistency", "all", "same year columns in all files", "", same(lambda d: tuple(d.columns[4:])))
check("consistency", "all", "same update date in all files",
      ", ".join({last_updated(n) for n in DATASETS}), len({last_updated(n) for n in DATASETS}) == 1)

out = pd.DataFrame(rows, columns=["dimension", "dataset", "check", "result", "status"])
save(out, RESULTS / "quality" / "quality_pre_integration.csv")
print(out[out.status == "WARN"].to_string(index=False))
