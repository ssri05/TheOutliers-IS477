# Data dictionary

All indicator values are percentages. `Country_Code` and `Year` together identify a row in the integrated table.

## Raw files: `data/gdp.csv`, `data/unemployment.csv`, `data/inflation.csv`

Each file starts with 4 metadata lines (data source and last updated date), then one row per country or region (266 rows) and one column per year from 1960 to 2025.

| Column | Type | Description |
|---|---|---|
| Country Name | text | World Bank country or region name |
| Country Code | text | ISO 3166-1 alpha-3 code |
| Indicator Name | text | Name of the indicator |
| Indicator Code | text | World Bank indicator code |
| 1960 ... 2025 | number | Value for that year, blank if not published |

| File | Indicator code | Meaning |
|---|---|---|
| gdp.csv | NY.GDP.MKTP.KD.ZG | Annual growth of real GDP (%) |
| unemployment.csv | SL.UEM.TOTL.ZS | Share of the labor force that is unemployed (%), ILO modeled estimate |
| inflation.csv | FP.CPI.TOTL.ZG | Annual change in consumer prices (%) |

## Integrated table: `data/cleaned_data.csv`

130 rows: 5 countries (USA, CAN, GBR, DEU, JPN) x 26 years (2000-2025).

| Column | Type | Description | Missing |
|---|---|---|---|
| Country | text | Country name | 0 |
| Country_Code | text | ISO 3166-1 alpha-3 code | 0 |
| Year | integer | 2000-2025 | 0 |
| GDP_Growth | number | GDP growth, annual % | 0 |
| Unemployment | number | Unemployment, % of labor force | 0 |
| Inflation | number | Consumer price inflation, annual % | 1 (USA 2025) |

The files in `data/interim/` are created by `scripts/clean_data.py` and have the same columns as one indicator of this table (with `Country Name` and `Country Code`). They are not committed.

## Results: `results/`

| File | Columns |
|---|---|
| descriptive_stats.csv | Country_Code, then mean, std, min and max for each indicator |
| period_means.csv | period, Country_Code, average GDP_Growth, Unemployment and Inflation in that period |
| us_vs_peers_by_year.csv | Year, indicator, usa, peer_mean (average of CAN, GBR, DEU, JPN), gap (usa minus peer_mean, percentage points) |
| us_vs_peers_summary.csv | period, indicator, years, usa_mean, peer_mean, mean_gap, years_usa_higher |
| correlations.csv | x, y, sample (all years or without 2020-2021), n, r (Pearson), p_value |
| okun_regression.csv | model, n, slope (change in unemployment per 1 point of GDP growth), r_squared, p_value |
| quality/quality_pre_integration.csv, quality/quality_post_integration.csv | dimension, dataset, check, result, status (PASS or WARN) |
| quality/cleaning_log.csv | dataset, operation, rows_after, note |
| provenance/acquisition_log.json | for each raw file: indicator, last updated date, SHA-256, whether it matches `data/checksums.sha256` |
| provenance/integration_log.json | join key, input sizes, matched and unmatched rows for each join, output rows |
