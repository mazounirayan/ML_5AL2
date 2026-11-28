from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = [
    "notebooks/01_data_preparation/tp_dataprep_2_sale.ipynb",
    "notebooks/02_visualisation/tp_dataprep_3_analyse_visualisation.ipynb",
    "notebooks/03_supervised/tp_classification.ipynb",
    "notebooks/04_unsupervised/tp_non_supervise.ipynb",
]


def main() -> None:
    missing = [path for path in EXPECTED if not (ROOT / path).is_file()]
    if missing:
        raise SystemExit(f"Notebooks manquants : {missing}")

    for path in EXPECTED:
        notebook = json.loads((ROOT / path).read_text(encoding="utf-8"))
        if notebook.get("nbformat") != 4:
            raise SystemExit(f"Format nbformat invalide : {path}")

    data_path = ROOT / "data/adults_dirty.csv"
    if not data_path.is_file():
        raise SystemExit("Données Adult fictives absentes. Lance : make data")

    frame = pd.read_csv(data_path)
    expected_columns = {
        "age",
        "workclass",
        "education_num",
        "hours_per_week",
        "capital_gain",
        "race",
        "sex",
        "data_source",
    }
    if set(frame.columns) != expected_columns:
        raise SystemExit(f"Colonnes Adult inattendues : {list(frame.columns)}")

    print("Smoke test : OK")


if __name__ == "__main__":
    main()
