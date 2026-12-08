#!/usr/bin/env bash
# Fallback orchestrator if Snakemake is unavailable: runs the same stage scripts in the same order.
# Usage (from anywhere):  bash run_all.sh
set -euo pipefail
cd "$(dirname "$0")"
for s in acquire_data assess_quality_raw clean_data integrate_data assess_quality_integrated analyze_indicators make_figures; do
  echo "=== scripts/$s.py ==="
  python scripts/$s.py
done
echo "workflow finished: see results/ and figures/"
