"""Quality checks on the integrated table.

Output: results/quality/quality_post_integration.csv
"""
import pandas as pd

from common import COUNTRIES, DATA, DATASETS, RESULTS, YEARS, read_raw, save

df = pd.read_csv(DATA / "cleaned_data.csv")
cols = [col for _, col in DATASETS.values()]
rows = []


def check(dimension, name, result, passed):
    rows.append([dimension, "integrated", name, result, "PASS" if passed else "WARN"])


# accuracy: every value should still equal the raw file value
diffs = 0
for name, (_, col) in DATASETS.items():
    raw = read_raw(name).set_index("Country Code")
    for r in df.itertuples():
        a, b = getattr(r, col), raw.loc[r.Country_Code, str(r.Year)]
        if not (pd.isna(a) and pd.isna(b)) and a != b:
            diffs += 1
check("accuracy", "values match the raw files", f"{diffs} differences in {df[cols].size} cells", diffs == 0)

# Okun's law: GDP growth and the change in unemployment should move in opposite directions
df["dU"] = df.groupby("Country_Code")["Unemployment"].diff()
r = pd.Series({c: g["GDP_Growth"].corr(g["dU"]) for c, g in df.groupby("Country_Code")})
check("accuracy", "GDP growth vs change in unemployment is negative in every country",
      ", ".join(f"{c} {v:.2f}" for c, v in r.items()), (r < 0).all())

# completeness
check("completeness", "country-year rows", f"{len(df)} of 130", len(df) == 130)
missing = df[df[cols].isna().any(axis=1)]
check("completeness", "rows with a missing value",
      ", ".join(f"{c} {y}" for c, y in zip(missing.Country_Code, missing.Year)) or "none", missing.empty)

# timeliness
check("timeliness", "years covered", f"{df.Year.min()}-{df.Year.max()}",
      (df.Year.min(), df.Year.max()) == (2000, 2025))

# consistency
dups = int(df.duplicated(["Country_Code", "Year"]).sum())
check("consistency", "duplicate country-year keys", str(dups), dups == 0)
check("consistency", "one name per country code", "",
      (df.groupby("Country_Code")["Country"].nunique() == 1).all())
check("consistency", "every country has all 26 years", "",
      (df.groupby("Country_Code")["Year"].nunique() == len(YEARS)).all() and set(df.Country_Code) == set(COUNTRIES))

out = pd.DataFrame(rows, columns=["dimension", "dataset", "check", "result", "status"])
save(out, RESULTS / "quality" / "quality_post_integration.csv")
print(out[out.status == "WARN"].to_string(index=False))
