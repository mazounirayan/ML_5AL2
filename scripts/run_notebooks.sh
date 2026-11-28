#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PYTHON="${PYTHON:-.venv/bin/python}"
NOTEBOOKS=(
  notebooks/01_data_preparation/tp_dataprep_2_sale.ipynb
  notebooks/02_visualisation/tp_dataprep_3_analyse_visualisation.ipynb
  notebooks/03_supervised/tp_classification.ipynb
  notebooks/04_unsupervised/tp_non_supervise.ipynb
)

"$PYTHON" scripts/generate_adult_demo.py
mkdir -p reports/executed

for notebook in "${NOTEBOOKS[@]}"; do
  "$PYTHON" -m jupyter nbconvert \
    --to notebook \
    --execute "$notebook" \
    --output-dir reports/executed \
    --ExecutePreprocessor.timeout=1800
 done
