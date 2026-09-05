from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import redis
from prometheus_client import Counter, make_asgi_app

app = FastAPI()
modele = joblib.load("models/modele.pkl")

# Partie 4 - Monitoring : route /metrics + compteur de predictions
app.mount("/metrics", make_asgi_app())
compteur = Counter("predictions_total", "Nombre de predictions")

# Partie 3 - Feature Store Redis
r = redis.Redis(host="localhost", port=6379)


class DonneesClient(BaseModel):
    age: float
    revenu: float
    anciennete: float
    # score_bancaire n'est plus envoye par le client : on le lit depuis Redis


@app.post("/predire")
def predire(donnees: DonneesClient):
    compteur.inc()

    score_bancaire = float(r.get("client:1234:score_bancaire"))

    score = modele.predict_proba(
        [[donnees.age, donnees.revenu, donnees.anciennete, score_bancaire]]
    )[0][1]
    return {"score": score, "decision": "accepte" if score > 0.5 else "refuse"}