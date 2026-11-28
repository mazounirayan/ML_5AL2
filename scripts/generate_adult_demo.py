"""Génère un jeu Adult fictif et volontairement imparfait.

Ce fichier ne contient pas de données réelles. Il sert uniquement à exécuter
les notebooks de préparation et de visualisation sans fichier privé.
"""
from __future__ import annotations

import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data/adults_dirty.csv"
COLUMNS = [
    "age",
    "workclass",
    "education_num",
    "hours_per_week",
    "capital_gain",
    "race",
    "sex",
    "data_source",
]


def main() -> None:
    rng = random.Random(42)
    rows: list[dict[str, object]] = []

    for index in range(240):
        age = rng.randint(17, 90)
        hours = rng.randint(1, 99)
        gain = rng.choice([0, 0, 0, 0, 1200, 3400, 7688, 15000])
        sex = rng.choice(["Male", "male", "M", "Female", "f", "FEMALE"])

        if index % 17 == 0:
            age = 0
        if index % 23 == 0:
            hours = 200
        if index % 29 == 0:
            sex = "unknown"
        if index % 31 == 0:
            gain = ""
        if index % 37 == 0:
            age = ""

        rows.append(
            {
                "age": age,
                "workclass": rng.choice(
                    ["Private", "State-gov", "Federal-gov", "Local-gov", "Self-emp-inc", ""]
                ),
                "education_num": rng.randint(1, 16),
                "hours_per_week": hours,
                "capital_gain": f"{gain:,}" if isinstance(gain, int) else gain,
                "race": rng.choice(
                    ["White", "Black", "Asian-Pac-Islander", "Amer-Indian-Eskimo", "Other"]
                ),
                "sex": sex,
                "data_source": "demo",
            }
        )

    rows.extend(dict(row) for row in rows[:12])
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Données fictives écrites : {OUTPUT} ({len(rows)} lignes)")


if __name__ == "__main__":
    main()
