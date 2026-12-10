# Integration

The three World Bank files each give one indicator for the same countries and years. We join them so that each row holds GDP growth, unemployment and inflation for one country in one year.

| File | Original producer | Column it adds |
|---|---|---|
| `data/gdp.csv` | National statistics offices, OECD, World Bank | `GDP_Growth` |
| `data/unemployment.csv` | International Labour Organization (modeled estimates) | `Unemployment` |
| `data/inflation.csv` | International Monetary Fund | `Inflation` |

**Key:** country code (ISO 3166-1 alpha-3) and year. We use the code instead of the country name because codes are the same in every file. `scripts/assess_quality_raw.py` checks that all three files have the same codes and the same year columns before the join.

```mermaid
erDiagram
    GDP          ||--|| COUNTRY_YEAR : "Country_Code, Year"
    UNEMPLOYMENT ||--|| COUNTRY_YEAR : "Country_Code, Year"
    INFLATION    ||--|| COUNTRY_YEAR : "Country_Code, Year"
    COUNTRY_YEAR {
        text Country
        text Country_Code PK
        int Year PK
        float GDP_Growth
        float Unemployment
        float Inflation
    }
```

**Steps** (`scripts/integrate_data.py`):

1. Read the three long tables from `data/interim/` (130 rows each).
2. Outer join unemployment to GDP on `Country Code` and `Year`, then inflation. `validate="one_to_one"` stops the script if a key appears twice.
3. Record matched and unmatched rows in `results/provenance/integration_log.json`. Both joins matched all 130 rows.
4. Rename and order the columns and save `data/cleaned_data.csv`.

We used an outer join so that a row missing from one file would show up with blanks instead of being dropped without notice.

**Checks** (`scripts/assess_quality_integrated.py`): 130 rows, no duplicate keys, all 26 years for every country, and all 390 values equal to the raw files. GDP growth and the change in unemployment are negatively correlated in every country, which is what we expect if the rows were lined up correctly.
