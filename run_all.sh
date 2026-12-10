#!/usr/bin/env bash
# Same steps as the Snakefile, for machines without Snakemake: bash run_all.sh
set -e
cd "$(dirname "$0")"
python scripts/acquire_data.py
python scripts/assess_quality_raw.py
python scripts/clean_data.py
python scripts/integrate_data.py
python scripts/assess_quality_integrated.py
python scripts/analyze_indicators.py
python scripts/make_figures.py
