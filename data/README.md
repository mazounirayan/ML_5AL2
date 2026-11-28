# Données

## Adult de démonstration

`data/adults_dirty.csv` est généré par `scripts/generate_adult_demo.py`.

- Source : données entièrement fictives.
- Licence : CC0.
- But : exécuter les notebooks 01 et 02 sans données privées.
- Le fichier est ignoré par Git et peut être recréé avec `make data`.

Le jeu original « Adult dégradé » utilisé pour les sorties historiques n’est pas livré. Les résultats correspondants sont conservés dans `docs/resultats.md` comme traces, pas comme résultats reproduits sur le jeu fictif.

## Wine Quality Red

- OpenML : dataset 40691, version 1.
- Source : UCI Wine Quality.
- Licence : CC BY 4.0.
- Citation : Cortez, P., Cerdeira, A., Almeida, F., Matos, T., Reis, J. Wine Quality.

## Spambase

- OpenML : dataset 44, version 1.
- Source : UCI Spambase.
- Licence : CC BY 4.0.
- Citation : Forman, G. Spambase.

Les notebooks OpenML nécessitent une connexion réseau au premier téléchargement.
