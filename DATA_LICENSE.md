# Data license and attribution

## Source data (data/gdp.csv, data/unemployment.csv, data/inflation.csv)

These three files are unmodified exports from the World Bank's World Development Indicators (WDI),
downloaded from the World Bank Open Data site. The World Bank publishes WDI under the
**Creative Commons Attribution 4.0 International license (CC BY 4.0)**
(<https://creativecommons.org/licenses/by/4.0/>; World Bank terms: <https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets>).
CC BY 4.0 permits copying, redistribution, and adaptation, including commercial use, provided that
appropriate credit is given, a link to the license is provided, and changes are indicated.

Required attribution: *World Bank, World Development Indicators (indicators NY.GDP.MKTP.KD.ZG, SL.UEM.TOTL.ZS,
FP.CPI.TOTL.ZG), exported with source vintage 2026-11-11, licensed under CC BY 4.0.*

The World Bank's Terms of Use for Datasets apply CC BY 4.0 to its datasets "unless specifically labeled otherwise" and add one
binding condition: some datasets and indicators come from third parties and may carry additional terms. The unemployment
series is a modeled estimate produced by the International Labour Organization (ILO) and distributed through WDI, and the
GDP and inflation series are compiled from national accounts and price statistics. The project plan records all three as
CC BY 4.0; we found no additional restriction on the indicator pages used, and we redistribute only a five-economy subset with
full attribution to the World Bank and the original compilers (ILO for unemployment).

## Derived data (data/interim/, data/cleaned_data.csv, results/, figures/)

These files are adaptations of the source data (filtered to five economies and 2000-2025, reshaped, joined,
and summarized). We release them under **CC BY 4.0** as well, with the same attribution to the World Bank and
the note that they were modified by the TheOutliers-IS477 team. Changes made are documented in
`results/quality/cleaning_log.csv` and `results/provenance/integration_log.json`.

## Software (scripts/, Snakefile, run_all.sh)

Released under the **MIT License** (see `LICENSE`).

## Documentation (README.md, docs/, StatusReport.md, ProjectPlan.md)

Released under CC BY 4.0.
