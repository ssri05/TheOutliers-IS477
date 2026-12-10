# Comparing Economic Trends across Five Major Economies (2000-2026)

Final Project Submission

## Contributors
- Sri - Raw Data and Licensing: Download the three indicator datasets, document sources and licensing conditions, and profile data structure and overall coverage
- Belle - Data Cleaning: Assess data quality, standardize fields and data types, reshape the datasets, and document decisions about missing values and duplicate records
- Lucia - Statistical Analysis: Document the datasets, contribute to integration and validation, calculate descriptive statistics, and analyze relationships among the indicators
- Yuxing - Modeling and Visualization: Develop the project overview and research questions, create trend and comparison visualizations, and conduct exploratory modeling where supported by the available data
- All Members - Review assessment results, document their contributions, and contribute to the final report and conclusion

## Summary
This project examines how GDP growth, unemployment, and consumer price inflation changed in the United States, Canada, the United Kingdom, Germany, and Japan from 2000 to 2025. We focused on how the United States compared with the other four countries and whether those differences changed during major economic events. The three indicators capture different aspects of economic conditions. GDP growth measures changes in output, unemployment describes labor market conditions, and consumer price inflation tracks changes in the prices households face. Examining these measures together gives a fuller picture of how the five countries experienced periods such as the global financial crisis and the COVID-19 pandemic.

Our main research question was how the United States compared with its four peers across the three indicators over time. We also examined whether GDP growth and inflation were associated with unemployment across the five countries. For each year with comparable data, we calculated the average for Canada, the United Kingdom, Germany, and Japan and compared it with the U.S. value. We examined these gaps across the full study period and within selected periods. This approach helped us identify differences that were easy to miss when looking only at the overall averages.

We used three annual datasets from the World Bank’s World Development Indicators, with one dataset for each indicator. We joined them using country code and year to create 130 records covering five countries and 26 years. The U.S. inflation value for 2025 was missing from the source data, so the U.S. and peer inflation averages were calculated over the same 25 years. The 2025 U.S. GDP growth and unemployment values were included in their respective comparisons.

U.S. GDP growth averaged 0.81 percentage points above the peer average. U.S. inflation was also higher on average across the years with comparable data. The overall unemployment gap was small, but its direction changed across periods. U.S. unemployment was lower than the peer average from 2000 to 2007 and higher during the 2008–2010 financial crisis period. This reversal illustrates how a small difference over the full study period can conceal larger differences during particular years.

Across the five countries, GDP growth had almost no linear correlation with the unemployment rate itself. It had a clearer negative correlation with the year-to-year change in unemployment (Pearson’s r = −0.60). In this dataset, higher GDP growth was associated with smaller increases or larger decreases in the unemployment rate from one year to the next. The relationship between consumer price inflation and the unemployment rate was weak. These findings describe associations within the selected countries and years.

The cross-country comparisons show that the United States had higher average GDP growth than its peers, while its relative labor market performance varied across periods. Integrating the three datasets made it possible to compare the indicators for the same countries and years and to distinguish differences in unemployment levels from differences in how unemployment changed over time. The repository documents the source data, cleaning decisions, and analysis steps so that readers can reproduce the comparisons and trace individual results back to the underlying observations.


## Data profile
For this project, we used three datasets from the World Bank's World Development indicators (WDI) database to compare economic conditions across five countries: The USA, Canada, the UK, Germany and Japan. The three indicators we focused on are GDP growth, unemployment, and consumer price inflation. Looking at these indicators together, we wanted to better understand how economic conditions have changed across these countries and how the indicators relate to one another between 2000 and 2025. 

All three datasets are available as CSV files through the WDI databas. The original files contain data for over 250 countries and economies with yearly observations from 1960 to 2025. Each dataset has columns for Country name, Country Code, Indicator Name, Indicator Code, and Individual Years. For our analysis, we reshaped the datasets so that each row represents one country in one year. This will allow us to combine all three datasets using country code and year.

1. **GDP Growth**

Source: World Bank (WDI). Original data came from national statistical organizations, central banks, OECD National Accounts, and World Bank estimates.

Structure: The CSV file contains 266 country records, with columns for country name, country code, indicator name, indicator code, and annual GDP growth values. The indicator measures the annual percentage change in GDP. We use data for the U.S., Canada, the UK, Germany, and Japan from 2000 to 2025 (2026 has not been fully updated yet).

Relevance: GDP growth allows us to compare economic performance across the five countries and see how the U.S. compares with the other four. It also helps us examine relationships between economic growth, unemployment, and inflation.

Ethical Consideration: The data is publicly available under the CC BY 4.0 license, which requires proper attribution. Since they contain aggregated national stats instead of personal info, there are no major privacy concerns.

Location: data Folder - gdp.csv

Source: https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG 

2. **Unemployment**

Source: World Bank (WDI). Original data came from International Labor Organization's Modeled Estimates database.

Structure: The CSV file contains 266 country records, with country identifiers and annual unemployment values. The indicator measures the percentage of the labor force that is unemployed, available for work, and actively seeking employment. We used data for the five selected countries from 2000 through the available years in 2026.

Relevance: Unemployment allows us to compare labor market conditions across the five countries, particularly how the U.S. performs relative to the others. We examined how unemployment relates to GDP growth and inflation.

Ethical Consideration: The data is publicly available under the CC BY 4.0 license, and doesn't contain any identifiable info. Since the figures are modeled estimates, they might differ from directly reported national unemployment statistics.

Location: data Folder - unemployment.csv

Source: https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS

3. **Inflation**

Source: World Bank (WDI). Original data came from the International Monetary Fund (IMF) International Financial statistics database.

Structure: The CSV file contains 266 country records, with country identifiers and annual inflation values. The indicator measures the annual percentage change in consumer prices based on the Consumer Price Index (CPI). We used data for the five slected countries from 2000 to 2025 (2026 not fully updated yet).

Relevance: Inflation allows us to compare changes in consumer prices across the five countries and examine how U.S. inflation differs from the other four. We also looked at how inflation relates to GDP growth and unemployment.

Ethical Consideration: The data is publicly available under the CC BY 4.0 license and contains no personally identifiable info. However, differences in how countries calculate their consumer price indexes might affect the outcomes.

Location: data Folder - inflation.csv

Source: https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG

## Data quality
We assessed the quality of our three datasets using four dimensions: accuracy, completeness, timeliness, and consistency. For **accuracy**, we used data from the World Bank's WDI, which collects info from other orgs. This provides a reliable source for our economic comparisons. However, some values are estimates, and countries may use slightly different methods to collect and report economic information. For **completeness**, we checked for missing observations across the five selected countries and our study period of 2000-2026. We will preserve missing values rather than replace them with zero or estimated figures so they do not distort our results.

For **timeliness**, the datasets contain historical economic information through the latest available reporting years. Although our research question covers 2000-2026, we will only use years for which data are available. It is also important to recognize that the World Bank may revise historical values as new information becomes available. For **consistency**, all three datasets share a similar original structure, including country names, country codes, indicator names, and annual values. We standardized the codes and years and combined them. We also checked for duplicate records, unmatched observations, and missing values to help ensure that the final dataset could be used for comparisons across all three indicators. These steps help maintain the reliability of our analysis while accounting for limitations in the original data.

## Data cleaning
**Parsing and filtering the raw files**

We cleaned the three World Development Indicators CSV files before integration. Each file began with four metadata lines before the table header and had a trailing comma that created an empty column. The shared CSV reader handled the byte-order mark, skipped the four metadata lines, and removed the empty column so that the country, indicator, and year fields could be read correctly.
The raw files included individual economies and regional aggregates. We filtered each file to the five countries in our study using their World Bank country codes (USA, CAN, GBR, DEU, and JPN). We kept the country and indicator identifiers and the annual columns from 2000 through 2025. Applying the same filters to each dataset gave all three indicators the same geographic scope and study period.

**Standardizing fields and checking for duplicates**

We standardized Country Code by converting the values to text, trimming surrounding spaces, and converting the codes to uppercase. This gave the three datasets a consistent identifier for matching records. We also converted the annual indicator values to numeric types using pd.to_numeric(). The cleaning script records any additional missing values introduced by this conversion, making it possible to distinguish values that could not be parsed from blanks already present in the source.
Before reshaping, we checked for duplicate country codes within each filtered file. Each row at that stage represented one country for one indicator, so a duplicate country row could create more than one record for the same country and year after reshaping. The check found zero duplicate country codes in all three files.

**Reshaping and preparing for integration**

The original files stored each year in a separate column. We used df.melt() to convert those columns into rows, with one row per country and year for each indicator. We converted Year to an integer and sorted the rows by country code and year. Each reshaped table contained 130 rows, covering five countries and 26 years. The integration script then performed one-to-one outer joins using Country Code and Year. The integrated dataset contained 130 unique country-year records.

**Handling missing values**

The only missing indicator value in the cleaned study data was U.S. consumer price inflation for 2025. We preserved it as NaN because the source file did not provide a value. We retained the country-year record so that the available U.S. GDP growth and unemployment values for 2025 could still be used. For the inflation comparison, we calculated both the U.S. and peer averages using the same 25 years, from 2000 through 2024. The cleaning script documents the missing observation, duplicate counts, and row counts for each step in results/quality/cleaning_log.csv.


## Findings

![Indicator trends](figures/fig1_trends.png)

The figure above shows the annual GDP growth, unemployment, and inflation for the five countries we have chosen to analyze, from 2000-2025. The shadings mark the 2008-2009 financial crisis and 2020 COVID-19. 

For GDP growth, there are two shocks that account for most of the variation. Average GDP growth was highest in the U.S. (2.22%) and Canada (2.11%) and lowest in Germany (1.08%) and Japan (0.78%). The U.S. was the steadiest (standard deviation 1.73) and the U.K. the most volatile (3.23). Each country's worst year was 2009 (U.S., Germany, Japan) or 2020 (Canada, U.K.), reaching -10.05% in the U.K. in 2020, and each best year followed within one to two years (8.54% in the U.K. in 2021). After COVID-19, the U.S. and Canada averaged about 2.6% growth in 2022-2025, while Germany averaged 0.17%. 

We noted that unemployment levels differ more by country than growth does. Canada averaged highest (6.96%) and Japan lowest (3.78%), and Japan had the lowest average in every period we examined. Germany was the most variable (standard deviation 2.65), since its rate fell from 11.19% in 2005 to 3.07% in 2023, and its period average dropped from 9.36% in 2000-2007 to 3.33% in 2022-2025. Unemployment in 2022-2025 averaged lower than in any earlier period in all five countries. 

When the crises occurred, we found that the GDP declines did not predict unemployment increases. In both the financial crisis and COVID-19, the U.S. had the mildest GDP decline (-2.58% in 2009, -2.08% in 2020) but the largest rise in unemployment (+5.01 points to 9.63% in 2010, and +4.39 points to 8.06% in 2020). Germany's unemployment never exceeded its 2007 level after the financial crisis and rose only 0.72 points in 2020 despite a -4.13% GDP decline. In every country, GDP growth turned positive the year after the trough. 

Inflation was similar until 2021 (except for Japan), then there was a surge in 2022. Average inflation was highest in the U.S. (2.58%) and U.K. (2.52%) and lowest in Japan (0.52%), where no period before 2022 averaged above 0.60%. In 2022 the U.S., U.K., Germany, and Canada all peaked between 6.80% and 8.00%, and Japan peaked a year later at 3.27%. At the peak, each country was 2.75 to 6.45 points above its 2015-2019 average, and none had returned to that average by its last year of data. The 2022-2025 period had the highest average inflation in all five countries, from 2.92% in Japan to 5.47% in the U.K. 

Event windows and periods are our own choices and differ in length, and annual data hide changes within a year. 

## Future work

One lesson from this project is that we should have agreed on our definitions earlier. Each of us chose periods and event windows while working on different pieces, so they ended up slightly different. The period table uses five periods, the period figure compares 2000-2019 with 2022-2025, and the trend figure shades only 2020 for COVID-19 even though the analysis uses 2020-2021. One way to avoid this would be to place these choices in scripts/common.py from the start. 

We also learned that averages alone can be misleading. The U.K.'s average GDP growth is 1.67%, but its median is 2.17% because 2020 was so low (-10.05%). Looking at medians, individual years, and period averages told us more than the overall means did. Since the data we are analyzing is annual, we can say which year something happened but not when within the year, so our recovery years are only approximate. 

If we had more time, the first thing we would do is move the notebook analysis into the workflow. The event, change-over-time, and period tables were made in the notebook, so they are not regenerated when someone runs Snakemake. By placing them in a script, we would make every number in our findings reproducible. 

We would also check how much our results depend on our own choices. We used an unweighted average of the four peers and picked the event windows ourselves. Trying a weighted average, other peer countries, and different windows would show whether the conclusions hold. 

Our regressions only include country effects. Adding year effects would show how much of the link between GDP growth and unemployment comes from shared shocks like 2009 and 2020, when all five countries were hit at the same time. However, we are only analyzing five countries, so we would also want more of them before trusting the estimates as much. The raw files go back to 1960 and cover many more countries, so we could add more peers and more recessions. We could also add indicators such as wages, labor force participation, and interest rates to help explain why unemployment reacted so differently to similar drops in GDP. 

Lastly, the unemployment series is a modeled estimate, and countries calculate inflation differently, so we would compare these series with national sources. We would also rerun everything once the 2025 U.S. inflation value and 2026 data are published. 

## Challenges

**Notebooks versus a workflow.** Our first cleaning and analysis lived in notebooks, which the course does not accept as the end-to-end workflow. We split them into single-purpose scripts and checked that the scripts reproduce the notebook's integrated dataset exactly, so earlier findings remained valid. The scripts share constants (countries, years, file locations) in one module to keep them consistent.

**Changing the study window.** The plan covered 2023-2026, then 2000-2026, and finally 2000-2025, because 2026 values are not published yet. We recorded the change in the [status report](StatusReport.md) and fixed the window in [scripts/common.py](scripts/common.py) so every stage uses the same one.

**A missing observation.** U.S. inflation for 2025 is blank. We retained the U.S. 2025 row, because its other two indicators exist, and handled the gap explicitly: the quality scripts report it as a warning, and the analysis uses the same 25 years for both the U.S. and peer inflation averages. Imputing a value would invent data for the year of greatest interest.

**Odd file format.** The WDI exports begin with four metadata lines, carry a byte-order mark and end every line with a trailing comma, which creates an unnamed empty column. The reading code skips the header, tolerates the BOM and drops the empty column, and the source vintage is parsed from the header so it can be checked across files.

**Showing integrity without a download source.** The World Bank files change when it revises data, so a hash of a fresh download will eventually differ from ours. We commit the exact files and their SHA-256 hashes and verify them at the start of every run; the optional download mode reports a mismatch as a source revision rather than as corruption.

**Coordinating four people on one pipeline.** Roles were split by stage (acquisition, cleaning, analysis, modeling), which worked well while each stage lived in its own notebook section but left no single path from raw data to results. Turning that into a workflow meant agreeing on file names and column names between stages: for example, the raw files use `Country Code` while the integrated table uses `Country_Code`, and the analysis scripts depend on that exact spelling. Centralizing shared names in [scripts/common.py](scripts/common.py) and testing the workflow from a clean copy of the repository were the practical remedies.

**Deciding what "accurate" means for aggregate indicators.** There is no ground truth against which to compare a published GDP growth rate. We settled on three kinds of evidence instead: plausibility ranges, agreement with known events (recessions in 2009 and 2020) and agreement across sources (the sign of the growth-unemployment relationship). These cannot prove that every value is correct, and we state them as evidence, not as proof.

**Interpreting a short, serially correlated panel.** With five countries, results are easy to over-read. We report the number of observations next to each statistic, repeat the key results without 2020-2021, and state plainly that the findings are associations.

## Reproducing

All paths are relative to the repository root, and all input data are included.

1. Clone the repository and enter it.
   ```bash
   git clone https://github.com/ssri05/TheOutliers-IS477.git
   cd TheOutliers-IS477
   git checkout final-project        # the final-project release tag
   ```
2. Create an environment and install dependencies.
   ```bash
   python -m venv .venv
   source .venv/bin/activate         # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Run the workflow from acquisition through analysis and figures (about 10 seconds).
   ```bash
   snakemake --cores 1
   ```
   If Snakemake is unavailable, `bash run_all.sh` runs the same seven scripts in the same order.
4. Check the results. The workflow regenerates `results/`, `figures/`, `data/interim/` and `data/cleaned_data.csv`. Compare `data/cleaned_data.csv` with the committed copy (they are byte-identical) and read `results/provenance/acquisition_log.json`, which should show `"status": "OK"` for all three raw files.

At the start of each run, the SHA-256 check compares raw file hashes with the committed hashes in `data/checksums.sha256`.

Workflow stages, inputs and outputs (see the [Snakefile](Snakefile)):

| Stage | Script | Reads | Writes |
|---|---|---|---|
| 1. Acquire and verify | [acquire_data.py](scripts/acquire_data.py) | `data/*.csv`, `data/checksums.sha256` | `results/provenance/acquisition_log.json` |
| 2. Quality before integration | [assess_quality_raw.py](scripts/assess_quality_raw.py) | raw files | `results/quality/quality_pre_integration.csv` |
| 3. Clean | [clean_data.py](scripts/clean_data.py) | raw files | `data/interim/*_long.csv`, `results/quality/cleaning_log.csv` |
| 4. Integrate | [integrate_data.py](scripts/integrate_data.py) | `data/interim/*_long.csv` | `data/cleaned_data.csv`, `results/provenance/integration_log.json` |
| 5. Quality after integration | [assess_quality_integrated.py](scripts/assess_quality_integrated.py) | `data/cleaned_data.csv`, raw files | `results/quality/quality_post_integration.csv` |
| 6. Analyze | [analyze_indicators.py](scripts/analyze_indicators.py) | `data/cleaned_data.csv` | `results/*.csv` |
| 7. Figures | [make_figures.py](scripts/make_figures.py) | `data/cleaned_data.csv` | `figures/*.png` |

Optional: `python scripts/acquire_data.py --download` re-downloads each indicator from the World Bank API into `data/downloaded/` (not committed) and reports whether it still matches the committed hash; a difference means the World Bank has revised the series. We could not test this option in our build environment, which had no access to the World Bank API; every other command above was run end to end on a fresh copy of the repository. Figures are regenerated on the same data and match the committed ones in content, but may differ at the pixel level across Matplotlib versions and fonts.

Documentation: [data dictionary](docs/data_dictionary.md), [integration notes](docs/integration.md), [machine-readable metadata](docs/schemaorg_metadata.json) (Schema.org Dataset, JSON-LD), [data license](DATA_LICENSE.md).

## References

**Data**

- World Bank. (2026). *GDP growth (annual %)* [Indicator NY.GDP.MKTP.KD.ZG], World Development Indicators. Washington, DC: The World Bank. Retrieved with source vintage 2026-11-11 from https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG. Licensed under CC BY 4.0.
- International Labour Organization, ILO modeled estimates, distributed through World Bank. (2026). *Unemployment, total (% of total labor force) (modeled ILO estimate)* [Indicator SL.UEM.TOTL.ZS], World Development Indicators. Retrieved with source vintage 2026-11-11 from https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS. Licensed under CC BY 4.0.
- International Monetary Fund, International Financial Statistics, distributed through World Bank. (2026). *Inflation, consumer prices (annual %)* [Indicator FP.CPI.TOTL.ZG], World Development Indicators. Retrieved with source vintage 2026-11-11 from https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG. Licensed under CC BY 4.0.
- World Bank. *Terms of Use for Datasets.* https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets

**Software**

- McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 56-61. (pandas)
- Harris, C. R., et al. (2020). Array programming with NumPy. *Nature, 585*, 357-362.
- Virtanen, P., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods, 17*, 261-272.
- Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90-95.
- Mölder, F., et al. (2021). Sustainable data analysis with Snakemake. *F1000Research, 10*, 33.
- Reitz, K., et al. *Requests: HTTP for Humans.* https://requests.readthedocs.io (used only by the optional `--download` mode)

**Background**

- Okun, A. M. (1962). Potential GNP: Its measurement and significance. *Proceedings of the Business and Economic Statistics Section of the American Statistical Association*, 98-104.
- Plale, B., & Kouper, I. (2017). The centrality of data: Data lifecycle and data pipelines. (Course reading on the USGS Science Data Lifecycle, IS 477.)
- U.S. Geological Survey. *Data Management: Science Data Lifecycle Model.* https://www.usgs.gov/data-management/data-lifecycle
