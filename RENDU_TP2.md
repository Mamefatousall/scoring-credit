# RENDU — TP2 : De l'automatisation à la plateforme sécurisée

## 1. Pipeline CI/CD
Pipeline GitLab (`.gitlab-ci.yml`) avec les 3 étapes `test`, `scan`, `build` qui passent au vert.
![alt text](image-1.png)

## 2. Déploiement Kubernetes
Deployment + Service (`deployment.yaml`) déployés, pod à l'état `Running`, API accessible via le Service.
![alt text](<Screenshot 2026-09-05 222907.png>) 
![alt text](<Screenshot 2026-09-05 215903.png>)

## 3. Feature Store Redis
Feature `client:1234:score_bancaire` écrite dans Redis et relue par l'API au moment de la prédiction.
![alt text](<Screenshot 2026-09-05 225642.png>) 
![alt text](<Screenshot 2026-09-05 224130.png>) 
![alt text](<Screenshot 2026-09-05 224628.png>)

## 4. Monitoring
Route `/metrics` active (compteur `predictions_total`) et rapport de dérive Evidently AI généré.
![alt text](image-2.png)
![alt text](image-3.png)
![alt text](image-4.png)

## 5. Accès sécurisé (RBAC)
Role `lecture-seule` appliqué, RoleBinding créé, accès en écriture refusé pour l'utilisateur restreint.
![alt text](image-5.png)
![alt text](image-6.png)
![alt text](image-7.png)
![alt text](image-8.png)