# Comparing Economic Trends across Five Major Economies (2000-2025)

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

All three datasets are available as CSV files through the WDI database. The original files contain data for over 250 countries and economies with yearly observations from 1960 to 2025. Each dataset has columns for Country name, Country Code, Indicator Name, Indicator Code, and Individual Years. For our analysis, we reshaped the datasets so that each row represents one country in one year. This will allow us to combine all three datasets using country code and year.

1. **GDP Growth**

Source: World Bank (WDI). Original data came from national statistical organizations, central banks, OECD National Accounts, and World Bank estimates.

Structure: The CSV file contains 266 country records, with columns for country name, country code, indicator name, indicator code, and annual GDP growth values. The indicator measures the annual percentage change in GDP. We use data for the U.S., Canada, the UK, Germany, and Japan from 2000 to 2025 (2026 has not been fully updated yet).

Relevance: GDP growth allows us to compare economic performance across the five countries and see how the U.S. compares with the other four. It also helps us examine relationships between economic growth, unemployment, and inflation.

Ethical Consideration: The data is publicly available under the CC BY 4.0 license, which requires proper attribution. Since they contain aggregated national stats instead of personal info, there are no major privacy concerns.

Location: [data/gdp.csv](data/gdp.csv)

Source: https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG 

2. **Unemployment**

Source: World Bank (WDI). Original data came from International Labor Organization's Modeled Estimates database.

Structure: The CSV file contains 266 country records, with country identifiers and annual unemployment values. The indicator measures the percentage of the labor force that is unemployed, available for work, and actively seeking employment. We used data for the five selected countries from 2000 to 2025.

Relevance: Unemployment allows us to compare labor market conditions across the five countries, particularly how the U.S. performs relative to the others. We examined how unemployment relates to GDP growth and inflation.

Ethical Consideration: The data is publicly available under the CC BY 4.0 license, and doesn't contain any identifiable info. Since the figures are modeled estimates, they might differ from directly reported national unemployment statistics.

Location: [data/unemployment.csv](data/unemployment.csv)

Source: https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS

3. **Inflation**

Source: World Bank (WDI). Original data came from the International Monetary Fund (IMF) International Financial statistics database.

Structure: The CSV file contains 266 country records, with country identifiers and annual inflation values. The indicator measures the annual percentage change in consumer prices based on the Consumer Price Index (CPI). We used data for the five selected countries from 2000 to 2025 (2026 not fully updated yet).

Relevance: Inflation allows us to compare changes in consumer prices across the five countries and examine how U.S. inflation differs from the other four. We also looked at how inflation relates to GDP growth and unemployment.

Ethical Consideration: The data is publicly available under the CC BY 4.0 license and contains no personally identifiable info. However, differences in how countries calculate their consumer price indexes might affect the outcomes.

Location: [data/inflation.csv](data/inflation.csv)

Source: https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG

## Data quality
We assessed the quality of our three datasets using four dimensions: accuracy, completeness, timeliness, and consistency. For **accuracy**, we used data from the World Bank's WDI, which collects info from other orgs. This provides a reliable source for our economic comparisons. However, some values are estimates, and countries may use slightly different methods to collect and report economic information. For **completeness**, we checked for missing observations across the five selected countries and our study period of 2000-2025. We will preserve missing values rather than replace them with zero or estimated figures so they do not distort our results.

For **timeliness**, the datasets contain historical economic information through the latest available reporting years. Although our research question covers 2000-2025, we will only use years for which data are available. It is also important to recognize that the World Bank may revise historical values as new information becomes available. For **consistency**, all three datasets share a similar original structure, including country names, country codes, indicator names, and annual values. We standardized the codes and years and combined them. We also checked for duplicate records, unmatched observations, and missing values to help ensure that the final dataset could be used for comparisons across all three indicators. These steps help maintain the reliability of our analysis while accounting for limitations in the original data.

We also turned these checks into two scripts, so they run every time the workflow runs. [scripts/assess_quality_raw.py](scripts/assess_quality_raw.py) checks the raw files before integration and writes [results/quality/quality_pre_integration.csv](results/quality/quality_pre_integration.csv). [scripts/assess_quality_integrated.py](scripts/assess_quality_integrated.py) checks the joined table and writes [results/quality/quality_post_integration.csv](results/quality/quality_post_integration.csv). Each row in these files names the dimension, the check, the result and PASS or WARN.

For accuracy, the raw-file script checks the indicator code in each file, makes sure every value is numeric, and flags values outside a plausible range (GDP growth between -30% and 30%, for example). We cannot compare a published growth rate with a "true" one, so we used known events as a test instead: all five economies should shrink in 2009 and 2020, and they do. After integration, we compared all 390 values in the joined table with the raw files and found no differences. We also checked that GDP growth and the change in unemployment are negatively correlated in every country (from -0.52 in the UK to -0.93 in Canada). Economists expect this pattern, so a positive value in any country would have made us suspect that rows were joined to the wrong country or year.

For completeness, all five countries are in all three files, and the only missing value from 2000 to 2025 is U.S. inflation for 2025. For timeliness, all three files carry the same "Last Updated Date" (2026-11-11), and every series reaches 2025 except U.S. inflation, which ends in 2024. For consistency, the three files use the same country codes and the same year columns, and there are no duplicate countries. The joined table has 130 rows, one name per country code, and no duplicate country-year keys. All three WARN results in these files come from the same missing U.S. 2025 inflation value, which we kept as a blank.

## Data cleaning
**Parsing and filtering the raw files**

We cleaned the three World Development Indicators CSV files before integration with [scripts/clean_data.py](scripts/clean_data.py). Each file began with four metadata lines before the table header and had a trailing comma that created an empty column. The shared CSV reader in [scripts/common.py](scripts/common.py) handled the byte-order mark, skipped the four metadata lines, and removed the empty column so that the country, indicator, and year fields could be read correctly.
The raw files included individual economies and regional aggregates. We filtered each file to the five countries in our study using their World Bank country codes (USA, CAN, GBR, DEU, and JPN). We kept the country and indicator identifiers and the annual columns from 2000 through 2025. Applying the same filters to each dataset gave all three indicators the same geographic scope and study period.

**Standardizing fields and checking for duplicates**

We standardized Country Code by converting the values to text, trimming surrounding spaces, and converting the codes to uppercase. This gave the three datasets a consistent identifier for matching records. We also converted the annual indicator values to numeric types using pd.to_numeric(). The cleaning script records any additional missing values introduced by this conversion, making it possible to distinguish values that could not be parsed from blanks already present in the source.
Before reshaping, we checked for duplicate country codes within each filtered file. Each row at that stage represented one country for one indicator, so a duplicate country row could create more than one record for the same country and year after reshaping. The check found zero duplicate country codes in all three files.

**Reshaping and preparing for integration**

The original files stored each year in a separate column. We used df.melt() to convert those columns into rows, with one row per country and year for each indicator. We converted Year to an integer and sorted the rows by country code and year. Each reshaped table contained 130 rows, covering five countries and 26 years. The integration script ([scripts/integrate_data.py](scripts/integrate_data.py)) then performed one-to-one outer joins using Country Code and Year. The integrated dataset contained 130 unique country-year records.

**Handling missing values**

The only missing indicator value in the cleaned study data was U.S. consumer price inflation for 2025. We preserved it as NaN because the source file did not provide a value. We retained the country-year record so that the available U.S. GDP growth and unemployment values for 2025 could still be used. For the inflation comparison, we calculated both the U.S. and peer averages using the same 25 years, from 2000 through 2024. The cleaning script documents the missing observation, duplicate counts, and row counts for each step in [results/quality/cleaning_log.csv](results/quality/cleaning_log.csv).

## Findings

![Indicator trends](figures/fig1_trends.png)

The figure above shows the annual GDP growth, unemployment, and inflation for the five countries we have chosen to analyze, from 2000-2025. The shadings mark the 2008-2009 financial crisis and 2020 COVID-19. 

For GDP growth, there are two shocks that account for most of the variation. Average GDP growth was highest in the U.S. (2.22%) and Canada (2.11%) and lowest in Germany (1.08%) and Japan (0.78%). The U.S. was the steadiest (standard deviation 1.73) and the U.K. the most volatile (3.23). Each country's worst year was 2009 (U.S., Germany, Japan) or 2020 (Canada, U.K.), reaching -10.05% in the U.K. in 2020. Canada, Germany, Japan and the U.K. had their best year right after their worst (8.54% in the U.K. in 2021), while the U.S. hit its low in 2009 and its high in 2021. After COVID-19, the U.S. and Canada averaged about 2.6% growth in 2022-2025, while Germany averaged 0.17%. 

We noted that unemployment levels differ more by country than growth does. Canada averaged highest (6.96%) and Japan lowest (3.78%), and Japan had the lowest average in every period we examined. Germany was the most variable (standard deviation 2.65), since its rate fell from 11.19% in 2005 to 3.07% in 2023, and its period average dropped from 9.36% in 2000-2007 to 3.33% in 2022-2025. Unemployment in 2022-2025 averaged lower than in any earlier period in all five countries. 

When the crises occurred, we found that the GDP declines did not predict unemployment increases. In both the financial crisis and COVID-19, the U.S. had the mildest GDP decline (-2.58% in 2009, -2.08% in 2020) but the largest rise in unemployment (+5.01 points to 9.63% in 2010, and +4.39 points to 8.06% in 2020). Germany's unemployment never exceeded its 2007 level after the financial crisis and rose only 0.72 points in 2020 despite a -4.13% GDP decline. In every country, GDP growth turned positive the year after the trough. 

Inflation was similar until 2021 (except for Japan), then there was a surge in 2022. Average inflation was highest in the U.S. (2.58%) and U.K. (2.52%) and lowest in Japan (0.52%), where no period before 2022 averaged above 0.60%. In 2022 the U.S., U.K., Germany, and Canada all peaked between 6.80% and 8.00%, and Japan peaked a year later at 3.27%. At the peak, each country was 2.75 to 6.45 points above its 2015-2019 average, and none had returned to that average by its last year of data. The 2022-2025 period had the highest average inflation in all five countries, from 2.92% in Japan to 5.47% in the U.K. 

Event windows and periods are our own choices and differ in length, and annual data hide changes within a year.

![GDP growth against the unemployment rate and against the change in unemployment](figures/fig4_relationships.png)

Looking at how the indicators relate across all five countries, GDP growth had almost no relationship with the level of unemployment (r = -0.03, n = 130) but a clear negative relationship with the yearly change in unemployment (r = -0.60, n = 125). In a regression of the change in unemployment on GDP growth, one extra point of growth goes with a 0.24-point drop in unemployment, or 0.26 with country fixed effects and 0.29 without 2020-2021. The slope is -0.74 for the U.S. and between -0.11 and -0.51 for the other four countries, so U.S. unemployment moves much more with growth than it does in the peer countries. This matches the large U.S. swings in 2009 and 2020 described above.

The numbers in this section come from [descriptive_stats.csv](results/descriptive_stats.csv), [period_means.csv](results/period_means.csv), [us_vs_peers_summary.csv](results/us_vs_peers_summary.csv), [correlations.csv](results/correlations.csv) and [okun_regression.csv](results/okun_regression.csv). The event-window comparisons were made in [data_analysis.ipynb](data_analysis.ipynb).

## Future work

One lesson from this project is that we should have agreed on our definitions earlier. Each of us chose periods and event windows while working on different pieces, so they ended up slightly different. The period table uses five periods, the period figure compares 2000-2019 with 2022-2025, and the trend figure shades only 2020 for COVID-19 even though the analysis uses 2020-2021. One way to avoid this would be to place these choices in scripts/common.py from the start. 

We also learned that averages alone can be misleading. The U.K.'s average GDP growth is 1.67%, but its median is 2.17% because 2020 was so low (-10.05%). Looking at medians, individual years, and period averages told us more than the overall means did. Since the data we are analyzing is annual, we can say which year something happened but not when within the year, so our recovery years are only approximate. 

If we had more time, the first thing we would do is move the notebook analysis into the workflow. The event, change-over-time, and period tables were made in the notebook, so they are not regenerated when someone runs Snakemake. By placing them in a script, we would make every number in our findings reproducible. 

We would also check how much our results depend on our own choices. We used an unweighted average of the four peers and picked the event windows ourselves. Trying a weighted average, other peer countries, and different windows would show whether the conclusions hold. 

Our regressions only include country effects. Adding year effects would show how much of the link between GDP growth and unemployment comes from shared shocks like 2009 and 2020, when all five countries were hit at the same time. However, we are only analyzing five countries, so we would also want more of them before trusting the estimates as much. The raw files go back to 1960 and cover many more countries, so we could add more peers and more recessions. We could also add indicators such as wages, labor force participation, and interest rates to help explain why unemployment reacted so differently to similar drops in GDP. 

Lastly, the unemployment series is a modeled estimate, and countries calculate inflation differently, so we would compare these series with national sources. We would also rerun everything once the 2025 U.S. inflation value and 2026 data are published.

We also learned how much the source of the data matters for reproducibility. The World Bank revises WDI several times a year, so the same download link can return different numbers a few months later. Saving the exact files with SHA-256 checksums meant we could always confirm that every run used the same data. In the future, a scheduled run of the download option could record each new release and show how much recent values, such as 2024 and 2025, change after they are first published. We could also publish the integrated dataset on Zenodo to get a DOI, which would make it easier for others to find and cite.

## Challenges

Most of our early work was in one notebook, [data_analysis.ipynb](data_analysis.ipynb). That was fine for exploring the data, but the project needs a workflow made of separate scripts. Splitting it into seven scripts took longer than we planned, because profiling, cleaning and analysis were mixed together and each step had to get clear inputs and outputs. After the split we checked that the scripts give the same values in [cleaned_data.csv](data/cleaned_data.csv) as the notebook, so the numbers in our status report still hold.

Our study window also changed twice. The plan said 2023-2026, then we moved to 2000-2026, and in the end we used 2000-2025 because the 2026 values are not out yet. Every change meant fixing text, code and figures. We wrote the change down in the [status report](StatusReport.md) and now keep the year range in one place, [scripts/common.py](scripts/common.py).

The World Bank files look like normal CSVs but are not. Each one starts with four lines of metadata, and every row ends with an extra comma, so pandas adds an empty column at the end. Now one shared function in `common.py` handles this for every script.

U.S. inflation for 2025 is missing in the source. We could have filled it with the 2024 value or an estimate, but then the most recent year, which is the one people care about most, would rest on a number we made up. We kept the U.S. 2025 row for GDP growth and unemployment, left inflation blank, and used 2000-2024 for both sides of the inflation comparison.

Data integrity was tricky because the World Bank updates WDI several times a year. If the acquisition script simply downloaded the latest files, a later run might use different numbers without anyone noticing. So we committed the exact files we used and their SHA-256 hashes in [data/checksums.sha256](data/checksums.sha256), and the first step of the workflow stops if they do not match. The `--download` option saves new copies in a separate folder, so a revision shows up in the log instead of replacing our data.

Coordinating four people on one pipeline also caused problems we did not expect. Since each of us owned a different stage, file and column names had to match between steps. The raw files use `Country Code`, for example, while the joined table uses `Country_Code`, and the analysis breaks if that name is off. Putting shared names in `common.py` and running the whole workflow from a fresh clone before submitting caught most of these.

Finally, it was easy to read too much into the results. With five countries and 26 years, one extreme year like 2020 can change a correlation a lot. For that reason the README gives the number of observations next to the main results, and we reran the key tests without 2020 and 2021 to make sure the pattern did not depend on COVID.

## Reproducing

Our project follows the USGS Science Data Lifecycle Model. We planned the work in [ProjectPlan.md](ProjectPlan.md), acquired the three World Bank files and recorded their SHA-256 hashes, then processed them by checking quality, cleaning and joining them by country code and year. We analyzed the joined table and preserve the raw files, scripts and results in this repository, which we publish through the final-project release with a [data dictionary](docs/data_dictionary.md) and [Schema.org metadata](docs/schemaorg_metadata.json). Quality checks run both before and after integration, which matches the model's idea that managing quality is part of every stage.

All input data are in the repository, and all paths are relative, so no download or manual step is needed.

1. Clone the repository and check out the final release.
   ```bash
   git clone https://github.com/ssri05/TheOutliers-IS477.git
   cd TheOutliers-IS477
   git checkout final-project
   ```
2. Create a virtual environment and install the packages in [requirements.txt](requirements.txt). The exact versions we tested with are in [requirements-freeze.txt](requirements-freeze.txt) (output of `pip freeze`).
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Run the whole workflow with [Snakemake](Snakefile). It takes a few seconds.
   ```bash
   snakemake --cores 1
   ```
   Without Snakemake, `bash run_all.sh` runs the same scripts in the same order ([run_all.sh](run_all.sh)).

The workflow runs these steps:

| Step | Script | Output |
|---|---|---|
| Check raw files against SHA-256 hashes | [acquire_data.py](scripts/acquire_data.py) | [acquisition_log.json](results/provenance/acquisition_log.json) |
| Quality checks before integration | [assess_quality_raw.py](scripts/assess_quality_raw.py) | [quality_pre_integration.csv](results/quality/quality_pre_integration.csv) |
| Clean and reshape | [clean_data.py](scripts/clean_data.py) | `data/interim/*_long.csv`, [cleaning_log.csv](results/quality/cleaning_log.csv) |
| Join on country code and year | [integrate_data.py](scripts/integrate_data.py) | [cleaned_data.csv](data/cleaned_data.csv), [integration_log.json](results/provenance/integration_log.json) |
| Quality checks after integration | [assess_quality_integrated.py](scripts/assess_quality_integrated.py) | [quality_post_integration.csv](results/quality/quality_post_integration.csv) |
| Analysis | [analyze_indicators.py](scripts/analyze_indicators.py) | tables in [results/](results) |
| Figures | [make_figures.py](scripts/make_figures.py) | [figures/](figures) |

The first step stops the workflow if any raw file does not match [data/checksums.sha256](data/checksums.sha256). After a run, the tables in `results/` should be identical to the committed copies. `data/cleaned_data.csv` has the same values, though some numbers can be written with one more or one fewer decimal digit depending on the pandas version. Figures can differ slightly at the pixel level with other Matplotlib versions or fonts.

To get the data again from the World Bank, run `python scripts/acquire_data.py --download`. This saves new copies in `data/downloaded/` (not committed) and records in the acquisition log whether they still match our hashes. A mismatch means the World Bank has revised the data since 2026-11-11, not that our files are damaged.

Other documentation: [data dictionary](docs/data_dictionary.md), [integration notes and ER diagram](docs/integration.md), [Schema.org metadata](docs/schemaorg_metadata.json), [data license](DATA_LICENSE.md), [code license](LICENSE).

## References

**Data**

- World Bank. (2026). *GDP growth (annual %)* (NY.GDP.MKTP.KD.ZG) [Data set]. World Development Indicators. Last updated 2026-11-11. https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG. CC BY 4.0.
- International Labour Organization, via World Bank. (2026). *Unemployment, total (% of total labor force) (modeled ILO estimate)* (SL.UEM.TOTL.ZS) [Data set]. World Development Indicators. Last updated 2026-11-11. https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS. CC BY 4.0.
- International Monetary Fund, via World Bank. (2026). *Inflation, consumer prices (annual %)* (FP.CPI.TOTL.ZG) [Data set]. World Development Indicators. Last updated 2026-11-11. https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG. CC BY 4.0.
- World Bank. (n.d.). *Terms of use for datasets*. https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets

**Software**

- Python Software Foundation. *Python* (Version 3). https://www.python.org
- McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 56-61. (pandas)
- Harris, C. R., et al. (2020). Array programming with NumPy. *Nature, 585*, 357-362.
- Virtanen, P., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods, 17*, 261-272.
- Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90-95.
- Mölder, F., et al. (2021). Sustainable data analysis with Snakemake. *F1000Research, 10*, 33.
- Reitz, K. *Requests: HTTP for Humans*. https://requests.readthedocs.io

**Background**

- Okun, A. M. (1962). Potential GNP: Its measurement and significance. *Proceedings of the Business and Economic Statistics Section of the American Statistical Association*, 98-104.
- U.S. Geological Survey. (n.d.). *Science data lifecycle model*. https://www.usgs.gov/data-management/data-lifecycle
