# Data dictionary

Units are percent unless noted. "Key" columns are the linkage keys used to join the three sources.

## 1. Raw WDI exports: `data/gdp.csv`, `data/unemployment.csv`, `data/inflation.csv`

Four non-tabular metadata lines (Data Source, Last Updated Date) precede the table. The table has one row per country or aggregate (266 rows) and one column per year (1960-2025).

| Column | Type | Description |
|---|---|---|
| Country Name | text | World Bank economy name |
| Country Code | text (key) | ISO 3166-1 alpha-3 code (World Bank also uses codes for regional aggregates) |
| Indicator Name | text | Indicator description; constant within a file |
| Indicator Code | text | World Bank indicator code; constant within a file |
| 1960 ... 2025 | float | Indicator value for that year; empty when not published |

| File | Indicator Code | Indicator Name | Definition |
|---|---|---|---|
| gdp.csv | NY.GDP.MKTP.KD.ZG | GDP growth (annual %) | Annual percentage growth of GDP at market prices based on constant local currency |
| unemployment.csv | SL.UEM.TOTL.ZS | Unemployment, total (% of total labor force) (modeled ILO estimate) | Share of the labor force without work but available for and seeking employment |
| inflation.csv | FP.CPI.TOTL.ZG | Inflation, consumer prices (annual %) | Annual percentage change in the cost of a basket of goods and services to the average consumer |

`data/checksums.sha256` stores the SHA-256 of each raw file.

## 2. Interim long tables: `data/interim/{gdp,unemployment,inflation}_long.csv`

| Column | Type | Description |
|---|---|---|
| Country Name | text | Economy name |
| Country Code | text (key) | ISO 3166-1 alpha-3 code: USA, CAN, GBR, DEU, JPN |
| Year | integer (key) | Calendar year, 2000-2025 |
| GDP_Growth / Unemployment / Inflation | float | The one indicator in this file; missing values stay empty |

## 3. Integrated table: `data/cleaned_data.csv` (130 rows = 5 countries x 26 years)

| Column | Type | Description | Missing |
|---|---|---|---|
| Country | text | Economy name | 0 |
| Country_Code | text (key) | ISO 3166-1 alpha-3 code | 0 |
| Year | integer (key) | Calendar year 2000-2025 | 0 |
| GDP_Growth | float | GDP growth, annual % (NY.GDP.MKTP.KD.ZG) | 0 |
| Unemployment | float | Unemployment, % of total labor force, modeled ILO estimate (SL.UEM.TOTL.ZS) | 0 |
| Inflation | float | Consumer price inflation, annual % (FP.CPI.TOTL.ZG) | 1 (USA 2025, not yet published) |

Unique key: (Country_Code, Year).

## 4. Analysis outputs: `results/`

| File | Columns |
|---|---|
| descriptive_stats.csv | country_code, indicator, n, mean, std, median, min, min_year, max, max_year |
| period_means.csv | period, country_code, indicator, n_years, mean |
| us_vs_peers_by_year.csv | indicator, Year, usa, peer_mean (unweighted mean of CAN, GBR, DEU, JPN), gap (usa - peer_mean, percentage points) |
| us_vs_peers_summary.csv | period, indicator, n_years, usa_mean, peer_mean, mean_gap, years_usa_higher |
| correlations.csv | relationship, sample, n, pearson_r, pearson_p, spearman_rho, within_country_r |
| okun_regression.csv | model, country_fixed_effects, n, slope_pp_per_1pct_growth, std_err, ci95_low, ci95_high, r_squared |

## 5. Quality and provenance logs: `results/quality/`, `results/provenance/`

| File | Columns / content |
|---|---|
| quality_pre_integration.csv, quality_post_integration.csv | dimension (accuracy, completeness, timeliness, consistency), dataset, check, result, expectation, status (PASS, WARN, INFO), note |
| cleaning_log.csv | dataset, step, operation, issue_addressed, rows_before, rows_after, detail |
| acquisition_log.json | per raw file: path, SHA-256, expected SHA-256, status, source, source vintage, rows, license |
| integration_log.json | linkage key, join type, input table sizes, matched/unmatched keys per join step, output file |
