# RENDU — TP1 : Du prototype au modèle servi

## 1. Dépôt Git
Projet structuré (`src/`, `data/`, `tests/`, `notebooks/`), versionné, avec un test qui passe.
> _Capture d'écran à insérer ici : `git log --oneline` + résultat de `poetry run pytest -v`_

## 2. Données versionnées
`data/train.csv` versionné avec DVC (fichier `data/train.csv.dvc` commité dans Git).
> _Capture d'écran à insérer ici : contenu de `data/train.csv.dvc` + `git status`_

## 3. Run MLflow
Run enregistré avec paramètre (`modele`), métrique (`precision`) et modèle (`sklearn` model).
> _Capture d'écran à insérer ici : interface `mlflow ui` (http://localhost:5000) montrant le run_

## 4. Image Docker
Image `scoring-credit:1.0` qui se construit et démarre sans erreur.
> _Capture d'écran à insérer ici : sortie de `docker build` + `docker run` sans erreur_

## 5. API fonctionnelle
Endpoint `/predire` testé avec succès.
> _Capture d'écran à insérer ici : réponse de la commande curl, ex. :_
> ```json
> {"score": 0.87, "decision": "accepte"}
> ```
