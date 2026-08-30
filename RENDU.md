# RENDU — TP1 : Du prototype au modèle servi

## 1. Dépôt Git
Projet structuré (`src/`, `data/`, `tests/`, `notebooks/`), versionné, avec un test qui passe.
![Git log1](<Screenshot 2026-08-30 153549.png>)


## 2. Données versionnées
`data/train.csv` versionné avec DVC (fichier `data/train.csv.dvc` commité dans Git).
![Git log2](<Screenshot 2026-08-30 153549.png>)

## 3. Run MLflow
Run enregistré avec paramètre (`modele`), métrique (`precision`) et modèle (`sklearn` model).
![Git log3](<Screenshot 2026-08-30 140943.png>)
![Git log4](<Screenshot 2026-08-30 144054.png>)
![Git log5](<Screenshot 2026-08-30 143949.png>)
![Git log6](<Screenshot 2026-08-30 143927.png>)

## 4. Image Docker
Image `scoring-credit:1.0` qui se construit et démarre sans erreur.
![Git log7](<Screenshot 2026-08-30 153723.png>)
![Git log8](<Screenshot 2026-08-30 151540.png>)

## 5. API fonctionnelle
Endpoint `/predire` testé avec succès.
![Git log9](<Screenshot 2026-08-30 151526.png>)
