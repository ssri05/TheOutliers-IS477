# Integration documentation

## Goal

Combine three complementary indicators, each from a different original producer, into one country-year table so that growth, labor-market conditions and price pressure can be analyzed together.

## Sources and what each contributes

| Source file | Producer (distributed via WDI) | Contributes | Grain |
|---|---|---|---|
| `data/gdp.csv` | National statistical offices, OECD, World Bank staff | `GDP_Growth` | country x year |
| `data/unemployment.csv` | ILO modeled estimates | `Unemployment` | country x year |
| `data/inflation.csv` | IMF International Financial Statistics | `Inflation` | country x year |

## Linkage key

`Country_Code` (ISO 3166-1 alpha-3) and `Year`. Both are present in all three sources with identical domains: the same five codes (USA, CAN, GBR, DEU, JPN) and the same year range (2000-2025). The pre-integration assessment checks this (`results/quality/quality_pre_integration.csv`, dataset `all`). Country *names* are carried along but not used as a key, because names can vary across sources while codes are stable.

## Integration schema

```mermaid
erDiagram
    GDP_GROWTH      ||--|| INTEGRATED : "Country_Code, Year"
    UNEMPLOYMENT    ||--|| INTEGRATED : "Country_Code, Year"
    INFLATION       ||--|| INTEGRATED : "Country_Code, Year"
    INTEGRATED {
        text Country
        text Country_Code PK
        int  Year PK
        float GDP_Growth
        float Unemployment
        float Inflation
    }
```

## Steps (`scripts/integrate_data.py`)

1. Read the three cleaned long tables from `data/interim/` (130 rows each, one per country-year).
2. Start from GDP growth and full-outer-join unemployment on (`Country Code`, `Year`), then inflation, each time with pandas `validate="one_to_one"`, which raises an error if either side has a duplicated key.
3. Record, at each step, rows after the join, matched keys, left-only keys and right-only keys (`results/provenance/integration_log.json`). Result: 130 matched keys, 0 left-only, 0 right-only at both steps.
4. Standardize column names (`Country`, `Country_Code`, `Year`, `GDP_Growth`, `Unemployment`, `Inflation`), sort by country and year, and write `data/cleaned_data.csv`.

An outer join is used deliberately: any key present in one source but not another would appear as a row with missing values instead of silently disappearing.

## Validation

`scripts/assess_quality_integrated.py` checks that the integrated table has 130 rows, no duplicate keys, one name per code, every year for every country, and that every integrated value equals the corresponding raw value (0 mismatches over 390 cells). It also checks that GDP growth and the change in unemployment correlate negatively within each country, which is what Okun's law predicts and which would be unlikely if rows had been misaligned.
