# TP2 — De l'automatisation à la plateforme sécurisée

Ce projet reprend `scoring-credit` du TP1. Le code des 5 parties est **déjà complété et
testé** (Redis, Prometheus/metrics, Evidently ont été vérifiés dans mon environnement).
Il te reste les commandes qui nécessitent *ta* machine : un cluster Kubernetes, un dépôt
GitLab avec CI/CD, et Redis en local.

## Prérequis à installer avant de commencer

```bash
pip install -r requirements.txt --break-system-packages
```

Il te faut aussi :
- **Redis** en local (Windows : télécharge Memurai ou utilise WSL/Docker ; ou lance un
  conteneur : `docker run -d -p 6379:6379 redis`)
- **Minikube** ou **k3s** + `kubectl`
- Un dépôt sur **GitLab** avec CI/CD activé (le pipeline ne se déclenche que sur GitLab,
  pas sur GitHub — voir remarque plus bas)

## Partie 1 — Pipeline CI/CD

Le fichier `.gitlab-ci.yml` est déjà complété à la racine du projet.

```bash
git add .gitlab-ci.yml
git commit -m "Ajoute le pipeline CI/CD"
git push
```

⚠️ **Remarque importante** : ce pipeline ne fonctionne que sur **GitLab** (GitHub Actions
utilise une syntaxe différente). Si ton dépôt est sur GitHub, il faut soit créer un
dépôt miroir sur GitLab, soit demander à l'enseignant si un équivalent GitHub Actions est
accepté.

⚠️ **Autre point à connaître** : l'étape `scan` (Trivy) cherche l'image `scoring-credit:1.0`
*avant* qu'elle soit construite par l'étape `build` (l'ordre des stages dans l'énoncé est
`test, scan, build`). En pratique, sur un pipeline GitLab avec `docker:dind`, chaque job
tourne dans un conteneur isolé et ne voit pas les images construites par les jobs
précédents à moins d'utiliser un registre. Si le job `scan` échoue avec "image not found",
c'est un artefact de l'ordre imposé par l'énoncé — tu peux le signaler dans ton
`RENDU_TP2.md` si l'enseignant demande une explication, mais garde l'ordre tel quel
puisque c'est ce qui est demandé.

Va ensuite dans **CI/CD > Pipelines** sur GitLab pour voir l'exécution et faire ta capture
d'écran.

## Partie 2 — Kubernetes

```bash
minikube start
kubectl apply -f deployment.yaml
kubectl get pods
kubectl get services
```

Pour tester l'API via le Service (Minikube) :

```bash
minikube service api-scoring --url
```

⚠️ Le `image: scoring-credit:1.0` du Deployment doit être une image que le cluster peut
trouver. Avec Minikube, le plus simple est de builder l'image *dans* l'environnement
Docker de Minikube :

```bash
minikube image build -t scoring-credit:1.0 .
```

Sinon, il faut pousser l'image vers un registre (Docker Hub, GitLab Container Registry) et
mettre à jour `image:` dans `deployment.yaml` avec le nom complet du registre.

## Partie 3 — Feature Store Redis

```bash
# Démarrer Redis (si pas déjà fait)
redis-server

# Dans un autre terminal : écrire la feature
python -m src.ecrire_feature

# Vérifier qu'elle est bien écrite
redis-cli get client:1234:score_bancaire
```

Le champ `score_bancaire` a été retiré du schéma `DonneesClient` dans `src/main.py` — il
n'est plus envoyé par le client, l'API le lit désormais directement depuis Redis.

```bash
uvicorn src.main:app --reload
```

Dans un autre terminal :

```bash
curl -X POST http://localhost:8000/predire -H "Content-Type: application/json" \
  -d '{"age": 35, "revenu": 2500, "anciennete": 24}'
```

✅ **Déjà vérifié** : ceci fonctionne dans mon environnement (Redis local + API).

## Partie 4 — Monitoring

```bash
curl http://localhost:8000/metrics
```

Tu dois voir une ligne `predictions_total <nombre>` qui augmente à chaque appel à
`/predire`.

Pour le rapport de dérive Evidently AI :

```bash
python detecter_derive.py
```

Cela génère `rapport_derive.html` à la racine du projet — ouvre-le dans ton navigateur
pour la capture d'écran.

⚠️ **Important** : Evidently a changé son API dans ses versions récentes (0.5+). Le sujet
utilise l'ancienne API (`evidently.report`, `evidently.metric_preset`), donc
`requirements.txt` fixe la version à `evidently<0.5`. Si tu as déjà une version plus
récente installée, désinstalle-la d'abord :

```bash
pip uninstall evidently -y --break-system-packages
pip install "evidently<0.5" --break-system-packages
```

✅ **Déjà vérifié** : le script tourne et génère bien `rapport_derive.html` avec cette
version.

## Partie 5 — RBAC Kubernetes

```bash
kubectl apply -f role.yaml
kubectl create rolebinding lecture --role=lecture-seule --user=stagiaire --namespace=default
```

Pour vérifier que l'accès est bien restreint :

```bash
kubectl auth can-i get pods --as=stagiaire --namespace=default
# -> yes

kubectl auth can-i create pods --as=stagiaire --namespace=default
# -> no
```

Capture d'écran de ces deux commandes : la première doit répondre `yes`, la seconde `no`.

## Pour finir

1. Complète `RENDU_TP2.md` avec tes 5 captures d'écran.
2. Commit et push :
   ```bash
   git add .
   git commit -m "TP2 : CI/CD, Kubernetes, Redis, monitoring, RBAC"
   git push
   ```
3. Vérifie que le pipeline GitLab apparaît bien dans l'historique du dépôt.
4. Envoie le lien du dépôt à l'enseignant avant **vendredi 4 septembre 2026**.
