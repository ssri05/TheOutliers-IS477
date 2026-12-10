# Run from the repository root: snakemake --cores 1

RAW = ["data/gdp.csv", "data/unemployment.csv", "data/inflation.csv"]
LONG = ["data/interim/gdp_long.csv", "data/interim/unemployment_long.csv", "data/interim/inflation_long.csv"]
TABLES = ["descriptive_stats", "period_means", "us_vs_peers_by_year", "us_vs_peers_summary", "correlations", "okun_regression"]
FIGS = ["fig1_trends", "fig2_us_vs_peers", "fig3_period_means", "fig4_relationships"]

rule all:
    input:
        "results/quality/quality_post_integration.csv",
        expand("results/{t}.csv", t=TABLES),
        expand("figures/{f}.png", f=FIGS)

rule acquire:
    input: RAW, "data/checksums.sha256"
    output: "results/provenance/acquisition_log.json"
    shell: "python scripts/acquire_data.py"

rule quality_raw:
    input: "results/provenance/acquisition_log.json"
    output: "results/quality/quality_pre_integration.csv"
    shell: "python scripts/assess_quality_raw.py"

rule clean:
    input: "results/quality/quality_pre_integration.csv"
    output: LONG, "results/quality/cleaning_log.csv"
    shell: "python scripts/clean_data.py"

rule integrate:
    input: LONG
    output: "data/cleaned_data.csv", "results/provenance/integration_log.json"
    shell: "python scripts/integrate_data.py"

rule quality_integrated:
    input: "data/cleaned_data.csv"
    output: "results/quality/quality_post_integration.csv"
    shell: "python scripts/assess_quality_integrated.py"

rule analyze:
    input: "data/cleaned_data.csv"
    output: expand("results/{t}.csv", t=TABLES)
    shell: "python scripts/analyze_indicators.py"

rule figures:
    input: "data/cleaned_data.csv"
    output: expand("figures/{f}.png", f=FIGS)
    shell: "python scripts/make_figures.py"
