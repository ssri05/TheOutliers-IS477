# TheOutliers-IS477 end-to-end workflow: acquisition -> quality (pre) -> cleaning -> integration
# -> quality (post) -> analysis -> figures.  Run from the repository root:  snakemake --cores 1
# Each rule calls one single-purpose script in scripts/.  Paths are relative to this file.

FIGS = ["fig1_trends", "fig2_us_vs_peers", "fig3_period_means", "fig4_relationships"]
RAW = ["data/gdp.csv", "data/unemployment.csv", "data/inflation.csv"]
LONG = ["data/interim/gdp_long.csv", "data/interim/unemployment_long.csv", "data/interim/inflation_long.csv"]
TABLES = ["descriptive_stats", "period_means", "us_vs_peers_by_year", "us_vs_peers_summary",
          "correlations", "okun_regression"]

rule all:
    input:
        "results/provenance/acquisition_log.json",
        "results/quality/quality_pre_integration.csv",
        "results/quality/cleaning_log.csv",
        "results/provenance/integration_log.json",
        "results/quality/quality_post_integration.csv",
        expand("results/{t}.csv", t=TABLES),
        expand("figures/{f}.png", f=FIGS)

rule acquire:            # SHA-256 integrity check of the raw WDI exports
    input: RAW, "data/checksums.sha256"
    output: "results/provenance/acquisition_log.json"
    shell: "python scripts/acquire_data.py"

rule assess_quality_raw: # accuracy, completeness, timeliness, consistency BEFORE integration
    input: "results/provenance/acquisition_log.json", RAW
    output: "results/quality/quality_pre_integration.csv"
    shell: "python scripts/assess_quality_raw.py"

rule clean:              # filter, type, reshape; logs every operation and the issue it addresses
    input: "results/quality/quality_pre_integration.csv", RAW
    output: LONG, "results/quality/cleaning_log.csv"
    shell: "python scripts/clean_data.py"

rule integrate:          # join the three indicators on (Country Code, Year)
    input: LONG
    output: "data/cleaned_data.csv", "results/provenance/integration_log.json"
    shell: "python scripts/integrate_data.py"

rule assess_quality_integrated:  # the four dimensions AFTER integration
    input: "data/cleaned_data.csv", "results/provenance/integration_log.json", RAW
    output: "results/quality/quality_post_integration.csv"
    shell: "python scripts/assess_quality_integrated.py"

rule analyze:            # descriptive statistics, US-vs-peers comparison, correlations, Okun regression
    input: "data/cleaned_data.csv", "results/quality/quality_post_integration.csv"
    output: expand("results/{t}.csv", t=TABLES)
    shell: "python scripts/analyze_indicators.py"

rule figures:            # four figures used in the README
    input: "data/cleaned_data.csv"
    output: expand("figures/{f}.png", f=FIGS)
    shell: "python scripts/make_figures.py"
