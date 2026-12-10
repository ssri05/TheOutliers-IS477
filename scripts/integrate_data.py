"""Join the three cleaned tables on Country Code and Year.

Output: data/cleaned_data.csv and results/provenance/integration_log.json
"""
import json

import pandas as pd

from common import DATA, DATASETS, INTERIM, RESULTS, save

key = ["Country Code", "Year"]
tables = {n: pd.read_csv(INTERIM / f"{n}_long.csv") for n in DATASETS}

merged = tables["gdp"]
log = {"key": key, "inputs": {n: len(t) for n, t in tables.items()}, "joins": []}
for name in ["unemployment", "inflation"]:
    right = tables[name].drop(columns="Country Name")
    merged = merged.merge(right, on=key, how="outer", validate="one_to_one", indicator=True)
    log["joins"].append({"table": name, **merged["_merge"].value_counts().astype(int).to_dict()})
    merged = merged.drop(columns="_merge")

merged = merged.rename(columns={"Country Name": "Country", "Country Code": "Country_Code"})
merged = merged[["Country", "Country_Code", "Year", "GDP_Growth", "Unemployment", "Inflation"]]
merged = merged.sort_values(["Country_Code", "Year"])
log["output_rows"] = len(merged)

save(merged, DATA / "cleaned_data.csv")
(RESULTS / "provenance").mkdir(parents=True, exist_ok=True)
(RESULTS / "provenance" / "integration_log.json").write_text(json.dumps(log, indent=2) + "\n")
