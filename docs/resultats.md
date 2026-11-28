# Résultats

Les valeurs ci-dessous proviennent des exécutions réalisées avec les versions de `requirements.txt`.

## 01 — Préparation de données Adult

Source : jeu fictif généré par `scripts/generate_adult_demo.py`.

- Entrée : 252 lignes × 8 colonnes.
- Doublons complets supprimés : 12.
- Valeurs manquantes avant imputation : 84.
- Sortie : 240 lignes × 7 colonnes.
- Valeurs manquantes finales : 0.
- Doublons finaux : 0.

## 02 — Analyse et visualisation

Source : sortie du notebook 01.

- η² `education_num` / `workclass` : 0,032.
- η² `age` / `workclass` : 0,031.
- η² `capital_gain` / `workclass` : 0,021.
- η² `hours_per_week` / `workclass` : 0,018.
- Corrélation Pearson `education_num` / `hours_per_week` : environ 0,131.

Les faibles valeurs η² montrent que les variables numériques séparent mal `workclass`.

## 03 — Classification supervisée

Source : OpenML Spambase, version 1.

| Modèle | Accuracy test | ROC-AUC test |
|---|---:|---:|
| XGBoost | 0,9414 | 0,9865 |
| Random Forest | 0,9501 | 0,9836 |
| Régression logistique | 0,9262 | 0,9688 |
| KNN | 0,9034 | 0,9627 |
| Arbre de décision | 0,9034 | 0,9266 |

- Modèle retenu : XGBoost.
- Erreur : 0,0586.
- ROC-AUC : 0,9865.
- Prédictions d’exemple : 5 spams sur 10.
- Artefact sauvegardé : modèle, scaler, noms des variables et nom du modèle dans un seul bundle Joblib.

Réserve : le jeu de test sert encore à choisir le modèle. Une validation croisée ou un jeu de validation séparé serait nécessaire pour une estimation indépendante.

## 04 — Apprentissage non supervisé

Source : OpenML Wine Quality Red, version 1.

- Données : 1 599 × 11.
- K-Means : k = 2, silhouette 0,2137.
- DBSCAN : eps = 2,75, min_samples = 5, 44 points de bruit, silhouette 0,4785.
- Isolation Forest : contamination = 0,02, 32 anomalies, silhouette 0,5267.
- CAH : linkage complete, k = 2, silhouette 0,6825.
- ARI contre les paliers de qualité : 0,0660.
- NMI contre les paliers de qualité : 0,0445.

Réserve : les silhouettes ne mesurent pas toutes la même chose. La CAH isole un groupe très petit et ne doit pas être présentée comme automatiquement supérieure.

## Sorties historiques d’origine

Ces valeurs étaient présentes dans les notebooks avant nettoyage. Elles ne sont pas reproduites avec le jeu Adult fictif et peuvent différer des résultats ci-dessus.

- TP2 Adult : 2 579 lignes × 7 colonnes après nettoyage.
- TP3 Adult : η² `education_num` = 0,045 et `age` = 0,035.
- Classification : XGBoost accuracy 0,9468 et ROC-AUC 0,9863.
- Non supervisé : silhouettes K-Means 0,2137, DBSCAN 0,4785, Isolation Forest 0,5267 et CAH 0,6825.
