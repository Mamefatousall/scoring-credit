import joblib
import mlflow
from sklearn.linear_model import LogisticRegression

from src.generer_donnees import generer_donnees

df = generer_donnees()
X, y = df.drop(columns=["decision"]), df["decision"]

with mlflow.start_run():
    mlflow.log_param("modele", "regression_logistique")
    modele = LogisticRegression().fit(X, y)
    precision = modele.score(X, y)
    mlflow.log_metric("precision", precision)
    mlflow.sklearn.log_model(modele, "modele")

    # Sauvegarde locale du modèle pour l'étape de conteneurisation (Partie 3)
    joblib.dump(modele, "models/modele.pkl")
    print(f"Précision (train) : {precision:.3f}")
