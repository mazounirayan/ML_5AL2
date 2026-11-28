# Machine Learning Notebooks

Travaux pratiques ESGI de machine learning : préparation de données, visualisation, classification supervisée et apprentissage non supervisé.

## Architecture du parcours

```mermaid
flowchart LR
    GEN[Script Python] --> DIRTY[Adult fictif et imparfait]
    DIRTY --> PREP[01 Préparation]
    PREP --> CLEAN[Adult nettoyé]
    CLEAN --> VIZ[02 Visualisation]

    SPAM[OpenML Spambase] --> SUP[03 Classification]
    WINE[OpenML Wine Quality Red] --> UNSUP[04 Non supervisé]
```

## Ce que j'ai fait

- Nettoyage de données : doublons, valeurs manquantes, formats et aberrations.
- Analyse exploratoire : corrélations, V de Cramér et rapport η².
- Classification supervisée : validation croisée, GridSearchCV, ROC-AUC et SHAP.
- Apprentissage non supervisé : K-Means, DBSCAN, Isolation Forest et CAH.

## Contenu des notebooks

| Notebook | Question | Méthode | Résultat reproduit |
|---|---|---|---|
| `01_data_preparation` | Comment nettoyer un jeu Adult imparfait ? | Règles métier, imputation, déduplication | 252 → 240 lignes, 0 NA, 0 doublon |
| `02_visualisation` | Quelles variables sont liées à `workclass` ? | Pearson, V de Cramér, η² | `education_num` η² = 0,032 |
| `03_supervised` | Quel modèle détecte le mieux le spam ? | CV, GridSearchCV, ROC-AUC, SHAP | XGBoost : accuracy 0,9414, ROC-AUC 0,9865 |
| `04_unsupervised` | Quels groupes apparaissent dans les vins rouges ? | K-Means, DBSCAN, Isolation Forest, CAH | K-Means k = 2, silhouette 0,2137 |

Détails et réserves : `docs/resultats.md`.

## Stack technique

- Python 3.12
- JupyterLab
- pandas, NumPy, SciPy
- scikit-learn
- XGBoost
- SHAP
- Joblib
- matplotlib et seaborn

## Lancer le projet

Prérequis : Python 3.12. Sur macOS, XGBoost nécessite OpenMP :

```bash
brew install libomp
```

Puis :

```bash
git clone https://github.com/mazounirayan/ML_5AL2.git && cd ML_5AL2
python3.12 -m venv .venv && source .venv/bin/activate && python -m pip install -r requirements.txt
make data test
jupyter lab
```

Les notebooks 03 et 04 téléchargent leurs données OpenML au premier lancement. Une connexion réseau est donc nécessaire.

## Exécuter tous les notebooks

```bash
make notebooks
```

Les copies exécutées sont écrites dans `reports/executed/`, ignoré par Git. Le notebook 01 génère `data/adults_cleaned.csv`, requis par le notebook 02.

## Tester

```bash
make test
```

Le smoke test vérifie les quatre notebooks, leur format et le schéma du jeu Adult fictif.

## Données et licences

- Adult de démonstration : données fictives, licence CC0.
- Wine Quality Red : OpenML 40691 version 1, source UCI, licence CC BY 4.0.
- Spambase : OpenML 44 version 1, source UCI, licence CC BY 4.0.
- Citations et provenance : `data/README.md`.

## Limites et pistes d'amélioration

- Le jeu Adult livré est fictif : il ne reproduit pas les résultats historiques du TP d’origine.
- Le choix du modèle de classification utilise encore le jeu de test ; ajouter un jeu de validation indépendant.
- Les notebooks OpenML dépendent du réseau et les temps de GridSearchCV peuvent être longs.
