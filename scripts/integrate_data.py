"""Stage 4: integration. Join the three cleaned indicator tables on (Country Code, Year).

Linkage key : Country Code (ISO 3166-1 alpha-3) + Year. Each table has exactly one row per key,
              so the join is validated as one-to-one. This is a real join across three sources,
              not a concatenation: each source contributes a different column.
Reads : data/interim/{gdp,unemployment,inflation}_long.csv
Writes: data/cleaned_data.csv                   the integrated country-year table
        results/provenance/integration_log.json  join keys, input/output sizes, match counts

Usage: python scripts/integrate_data.py
"""
import json

import pandas as pd

from common import DATA, DATASETS, INTERIM, PROVENANCE, rel

KEY = ["Country Code", "Year"]


def main():
    tables = {n: pd.read_csv(INTERIM / f"{n}_long.csv") for n in DATASETS}
    base_name = "gdp"
    merged = tables[base_name][["Country Name", *KEY, DATASETS[base_name]["value"]]]
    steps = [{"step": f"start from {base_name}", "rows": len(merged)}]
    for name in ("unemployment", "inflation"):
        col = DATASETS[name]["value"]
        right = tables[name][[*KEY, col]]
        keys_left = set(map(tuple, merged[KEY].values))
        keys_right = set(map(tuple, right[KEY].values))
        merged = merged.merge(right, on=KEY, how="outer", validate="one_to_one", indicator=True)
        both = int((merged["_merge"] == "both").sum())
        steps.append({"step": f"outer join {name} on {KEY}", "rows_after": len(merged), "matched_keys": both,
                      "left_only": len(keys_left - keys_right), "right_only": len(keys_right - keys_left)})
        merged = merged.drop(columns="_merge")

    merged = merged.rename(columns={"Country Name": "Country", "Country Code": "Country_Code"})
    merged = merged.sort_values(["Country_Code", "Year"]).reset_index(drop=True)
    merged = merged[["Country", "Country_Code", "Year", "GDP_Growth", "Unemployment", "Inflation"]]
    merged.to_csv(DATA / "cleaned_data.csv", index=False)

    PROVENANCE.mkdir(parents=True, exist_ok=True)
    log = {
        "linkage_key": ["Country_Code (ISO 3166-1 alpha-3)", "Year"],
        "join_type": "outer, validated one-to-one",
        "inputs": {n: {"file": rel(INTERIM / f"{n}_long.csv"), "rows": len(t), "contributes": DATASETS[n]["value"]}
                   for n, t in tables.items()},
        "steps": steps,
        "output": {"file": rel(DATA / "cleaned_data.csv"), "rows": len(merged), "columns": list(merged.columns)},
    }
    out = PROVENANCE / "integration_log.json"
    out.write_text(json.dumps(log, indent=2) + "\n")
    print(f"wrote {rel(DATA / 'cleaned_data.csv')}  {merged.shape}")
    print(f"wrote {rel(out)}")


if __name__ == "__main__":
    main()
