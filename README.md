# Scoring Crédit — TP1 MLOps

Ce projet est **entièrement complété et testé** (code + tests passent). Il ne te reste
que les commandes qui nécessitent *ta* machine (Git/GitHub, Docker Desktop, DVC remote,
MLflow UI dans un navigateur) — je ne peux pas les exécuter à ta place depuis ici.

## Étape 0 — Récupérer le projet et installer les dépendances

```bash
cd scoring-credit
poetry install          # ou : pip install pandas scikit-learn mlflow fastapi uvicorn pydantic joblib dvc pytest
```

## Partie 1 — Structurer le projet (déjà fait)

L'arborescence, `pyproject.toml` et le test sont déjà en place et **le test passe** :

```bash
poetry run pytest -v
```

Il ne te reste qu'à initialiser Git et committer :

```bash
git init
git add .
git commit -m "Structure initiale du projet"
```

## Partie 2 — Versionner les données et suivre l'expérience

```bash
# Génère les données (nécessaire avant dvc add)
poetry run python -m src.generer_donnees

# Versionner avec DVC
dvc init
dvc add data/train.csv
git add data/train.csv.dvc .gitignore
git commit -m "Versionne les données"

# Entraîner (log MLflow + sauvegarde models/modele.pkl)
poetry run python -m src.entrainer

# Voir le run dans l'UI
poetry run mlflow ui
# -> ouvrir http://localhost:5000 et faire la capture d'écran
```

## Partie 3 — Conteneuriser avec Docker

Il te faut Docker Desktop (ou Podman) lancé localement.

```bash
docker build -t scoring-credit:1.0 .
docker run -p 8000:8000 scoring-credit:1.0
```

⚠️ Avant de builder, assure-toi d'avoir un `poetry.lock` à jour (généré par `poetry lock`
ou `poetry install`), sinon `COPY pyproject.toml poetry.lock ./` échouera.

```bash
poetry lock
```

## Partie 4 — Servir le modèle via l'API

En local (sans Docker), pour tester rapidement :

```bash
poetry run uvicorn src.main:app --reload
```

Puis dans un autre terminal :

```bash
curl -X POST http://localhost:8000/predire -H "Content-Type: application/json" \
  -d '{"age": 35, "revenu": 2500, "anciennete": 24, "score_bancaire": 0.7}'
```

Résultat attendu (les valeurs varient selon l'entraînement) :

```json
{"score": 0.87, "decision": "accepte"}
```

✅ **J'ai déjà vérifié que ceci fonctionne** dans mon environnement : le test pytest
passe, l'entraînement MLflow tourne et sauvegarde `models/modele.pkl`, et l'API renvoie
bien une réponse 200 sur `/predire`.

## Pour finir

1. Complète `RENDU.md` avec tes captures d'écran (les 5 livrables).
2. Pousse le dépôt sur GitHub/GitLab :
   ```bash
   git remote add origin <URL_DE_TON_DEPOT>
   git branch -M main
   git push -u origin main
   ```
3. Vérifie que le dépôt reste **public** jusqu'à la correction.
4. Envoie le lien du dépôt à l'enseignant avant dimanche 30 août 23h59.
