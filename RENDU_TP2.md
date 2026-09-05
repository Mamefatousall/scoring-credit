# RENDU — TP2 : De l'automatisation à la plateforme sécurisée

## 1. Pipeline CI/CD
Pipeline GitLab (`.gitlab-ci.yml`) avec les 3 étapes `test`, `scan`, `build` qui passent au vert.
> _Capture d'écran à insérer ici : page "CI/CD > Pipelines" de GitLab montrant les 3 jobs en vert_

## 2. Déploiement Kubernetes
Deployment + Service (`deployment.yaml`) déployés, pod à l'état `Running`, API accessible via le Service.
> _Capture d'écran à insérer ici : `kubectl get pods` + `kubectl get services`_

## 3. Feature Store Redis
Feature `client:1234:score_bancaire` écrite dans Redis et relue par l'API au moment de la prédiction.
> _Capture d'écran à insérer ici : `redis-cli get client:1234:score_bancaire` + réponse de `curl .../predire`_

## 4. Monitoring
Route `/metrics` active (compteur `predictions_total`) et rapport de dérive Evidently AI généré.
> _Capture d'écran à insérer ici : sortie de `curl .../metrics` + aperçu de `rapport_derive.html` ouvert dans le navigateur_

## 5. Accès sécurisé (RBAC)
Role `lecture-seule` appliqué, RoleBinding créé, accès en écriture refusé pour l'utilisateur restreint.
> _Capture d'écran à insérer ici : tentative refusée, ex. `kubectl auth can-i create pods --as=stagiaire` → `no`_
