# Data license

## Raw data

`data/gdp.csv`, `data/unemployment.csv` and `data/inflation.csv` are unmodified downloads from the World Bank's World Development Indicators (last updated 2026-11-11). The World Bank releases its datasets under the Creative Commons Attribution 4.0 license (CC BY 4.0) unless a dataset says otherwise, and notes that some indicators come from third parties that may add their own terms ([World Bank terms of use for datasets](https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets)). The unemployment series is an ILO modeled estimate and the inflation series comes from the IMF. We found no extra restrictions on the three indicator pages, so we redistribute the files with credit to the World Bank and to the original producers.

Attribution: World Bank, World Development Indicators, indicators NY.GDP.MKTP.KD.ZG, SL.UEM.TOTL.ZS and FP.CPI.TOTL.ZG, CC BY 4.0.

## Data we created

`data/cleaned_data.csv`, the tables in `results/` and the figures in `figures/` are derived from the raw data and are also released under CC BY 4.0, with the same attribution. Our changes (filtering to five countries and 2000-2025, reshaping and joining) are recorded in `results/quality/cleaning_log.csv` and `results/provenance/integration_log.json`.

## Code

The scripts, `Snakefile` and `run_all.sh` are under the MIT License (see `LICENSE`).
