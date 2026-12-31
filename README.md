# Docker Compose Network                                          ![CI/CD](https://github.com/tatchumsimocarel-design/Docker_Compose/actions/workflows/ci-cd.yml/badge.svg)
## 1. Présentation du projet

Ce projet consiste à concevoir et déployer une solution
automatisée de supervision réseau reposant sur une
architecture multicon­teneur avec Docker Compose.

La solution permet de surveiller la disponibilité ICMP
des équipements réseau, de générer des rapports et
de visualiser les indicateurs de supervision depuis
une interface web dynamique hébergée par Nginx.

## 2. Objectifs

- Orchestrer plusieurs services avec Docker Compose.
- Automatiser les tests de connectivité réseau.
- Calculer les indicateurs de disponibilité.
- Déployer un serveur web Nginx.
- Concevoir un tableau de bord dynamique.
- Assurer la persistance des données.
- Configurer le redémarrage automatique des services.

## 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Ubuntu | Environnement Linux |
| VMware | Virtualisation |
| Docker | Conteneurisation |
| Docker Compose | Orchestration des services |
| Nginx | Serveur web HTTP |
| Bash | Automatisation de la supervision |
| Python | Analyse des mesures réseau |
| HTML | Structure du tableau de bord |
| CSS | Mise en forme de l'interface |
| JavaScript | Calcul et actualisation des KPI |
| YAML | Configuration des services |
| Git et GitHub | Gestion de versions |

## 4. Architecture de la solution

```text
              Navigateur Web
                     |
              HTTP - Port 8080
                     |
              Conteneur Nginx
                     |
           Lecture des fichiers
                     |
         +-----------+-----------+
         |                       |
   monitoring.csv     availability_report.txt
         |                       |
         +-----------+-----------+
                     |
          Conteneur Monitoring
                     |
              Bash et Python
                     |
               Tests ICMP
                     |
             Hôtes supervisés
```

Les deux conteneurs sont orchestrés par Docker Compose
et associés à un réseau Docker de type Bridge.

Les données sont partagées à travers des Bind Mounts.

## 5. Structure du projet

```text
docker-compose-network-monitoring/
├── compose.yaml
├── Dockerfile
├── README.md
├── .dockerignore
├── .gitignore
├── config/
│   └── hosts.txt
├── docs/
├── logs/
├── nginx/
│   └── default.conf
├── reports/
├── scripts/
│   ├── analyze.py
│   ├── monitor.sh
│   ├── run_loop.sh
│   └── run_monitoring.sh
└── web/
    └── index.html
```

## 6. Fonctionnement de la supervision

Le conteneur Monitoring réalise les opérations suivantes :

1. Lire les adresses IP depuis le fichier hosts.txt.
2. Effectuer des tests de connectivité ICMP.
3. Déterminer l'état UP ou DOWN de chaque hôte.
4. Enregistrer les résultats dans un fichier CSV.
5. Calculer les taux de disponibilité avec Python.
6. Générer un rapport de supervision.
7. Attendre 300 secondes avant le prochain cycle.

## 7. Tableau de bord

Le tableau de bord permet de visualiser :

- Le nombre d'hôtes supervisés.
- Le nombre d'hôtes accessibles.
- Le nombre d'hôtes inaccessibles.
- Le taux de disponibilité global.
- Le nombre de tests par hôte.
- Le taux de disponibilité individuel.
- Les barres de disponibilité.
- L'historique des mesures réseau.

Les données sont actualisées automatiquement toutes
les 10 secondes.

## 8. Hôtes supervisés

| Adresse IP | Description |
|---|---|
| 127.0.0.1 | Boucle locale du conteneur |
| 8.8.8.8 | Google DNS |
| 1.1.1.1 | Cloudflare DNS |
| 9.9.9.9 | Quad9 DNS |
| 192.0.2.1 | Adresse de documentation utilisée pour simuler un échec |

## 9. Indicateurs de performance

La disponibilité ICMP est calculée selon la formule :

Disponibilité (%) = (Tests réussis / Tests totaux) × 100

## 10. Résultats expérimentaux

Les trois premiers cycles documentés ont permis
d'obtenir les résultats suivants :

| Indicateur | Résultat |
|---|---:|
| Hôtes supervisés | 5 |
| Cycles de supervision | 3 |
| Nombre total de mesures | 15 |
| Tests réussis | 12 |
| Tests échoués | 3 |
| Disponibilité ICMP globale | 80 % |

| Adresse IP | État observé | Disponibilité |
|---|---|---:|
| 127.0.0.1 | UP | 100 % |
| 8.8.8.8 | UP | 100 % |
| 1.1.1.1 | UP | 100 % |
| 9.9.9.9 | UP | 100 % |
| 192.0.2.1 | DOWN | 0 % |

L'échec sur l'adresse 192.0.2.1 permet de vérifier
la détection des hôtes inaccessibles.

## 11. Installation et déploiement

### Prérequis

- Linux
- Git
- Docker
- Docker Compose V2

### Cloner le dépôt

```bash
git clone https://github.com/tatchumsimocarel-design/Docker_Compose.git
cd Docker_Compose
```

### Configurer les identifiants utilisateur

```bash
printf 'MONITOR_UID=%s\nMONITOR_GID=%s\n' "$(id -u)" "$(id -g)" > .env
```

### Construire et démarrer les services

```bash
sudo docker compose up -d --build
```

### Vérifier les conteneurs

```bash
sudo docker compose ps
```

### Accéder au tableau de bord

Depuis le navigateur de la machine hébergeant Docker :

http://localhost:8080

### Consulter les logs

```bash
sudo docker compose logs -f monitoring
```

### Arrêter les services

```bash
sudo docker compose down
```

## 12. Persistance des données

Les fichiers CSV et les rapports sont stockés
dans les dossiers logs et reports de la machine hôte.

Les Bind Mounts permettent de conserver les mesures
après la suppression et la recréation des conteneurs.

Le serveur Nginx accède aux données en lecture seule.

## 13. Automatisation et sécurité

- Exécution périodique de la supervision sans Cron.
- Attente de cinq minutes entre deux cycles.
- Politique de redémarrage unless-stopped.
- Exécution du service Monitoring sans privilèges root.
- Montage des fichiers Nginx en lecture seule.
- Accès HTTP limité à la boucle locale.
- Exclusion des fichiers générés du dépôt Git.

## 14. Tests et validation

Les tests réalisés ont permis de valider :

- Le déploiement des deux conteneurs.
- La création du réseau Docker Bridge.
- La réponse HTTP 200 OK du serveur Nginx.
- La détection des hôtes UP et DOWN.
- La génération des rapports.
- L'exécution répétée des cycles de supervision.
- L'actualisation dynamique du tableau de bord.
- La conservation des données après recréation
  des conteneurs.

## 15. Limites et perspectives

La solution mesure uniquement la disponibilité ICMP.
Elle ne permet pas de garantir la disponibilité
complète des services applicatifs.

Les mesures sont suspendues lorsque la machine
virtuelle est arrêtée.

Les améliorations envisagées sont :

- Mesurer la latence et les pertes de paquets.
- Intégrer Prometheus et Grafana.
- Configurer des alertes automatiques.
- Mettre en place un pipeline CI/CD.
- Ajouter des tests automatisés.
- Déployer la solution dans un environnement Cloud.
- Mettre en place une rotation des fichiers de logs.

## 16. Compétences développées

- Administration Linux.
- Orchestration de conteneurs.
- Automatisation Bash et Python.
- Supervision des réseaux IP.
- Configuration d'un serveur Nginx.
- Gestion du stockage persistant.
- Développement d'un tableau de bord web.
- Analyse des indicateurs de disponibilité.
- Diagnostic et résolution des incidents.
- Documentation technique.

Domaines : Réseaux IP, Télécommunications,
Infrastructure IT, DevOps et Cloud Computing.

## 18. Aperçu du tableau de bord

![Network Monitoring Dashboard](docs/dashboard.png)

## 19. Intégration et livraison continues (CI/CD)

Le projet intègre un pipeline CI/CD automatisé avec
GitHub Actions afin de garantir la validation et la
distribution de l'image Docker.

### Intégration continue (CI)

- Validation automatique de la configuration Docker Compose.
- Construction des images Docker.
- Démarrage automatique des conteneurs.
- Vérification de l'accessibilité du tableau de bord HTTP.
- Vérification des données et rapports de supervision.
- Détection automatique des erreurs.
- Nettoyage des conteneurs après les tests.

### Livraison continue (CD)

- Versionnement sémantique avec les tags Git.
- Authentification automatique auprès de GHCR.
- Publication de l'image Docker après validation des tests.
- Distribution publique de l'image de supervision.

### Architecture CI/CD

Git Push / Pull Request / Git Tag
              |
              v
       GitHub Actions
              |
              v
        Docker Build
              |
              v
       Tests automatisés
              |
              v
      Validation du pipeline
              |
              v
 Publication GHCR (si tag de version)

## 20. Télécharger l'image Docker

L'image de supervision est disponible publiquement
sur GitHub Container Registry.

Version : v1.0.0

    docker pull ghcr.io/tatchumsimocarel-design/docker_compose:v1.0.0

### Exécuter l'image

    docker run --rm ghcr.io/tatchumsimocarel-design/docker_compose:v1.0.0

Cette image permet d'exécuter un cycle de supervision
réseau indépendamment du tableau de bord Nginx.

## 21. Compétences DevOps développées

- Git et GitHub
- Gestion des branches et Pull Requests
- GitHub Actions
- Intégration continue (CI)
- Livraison continue (CD)
- Automatisation des tests
- Docker et Docker Compose
- GitHub Container Registry (GHCR)
- Versionnement sémantique
- Analyse des journaux et résolution des incidents
- Supervision réseau automatisée
## 22. Tests automatisés avec Pytest

Afin de garantir la fiabilité du système de supervision réseau,
une stratégie de tests automatisés a été mise en place.

### Types de tests réalisés

- Tests unitaires du calcul de disponibilité.
- Tests de lecture et de validation des fichiers CSV.
- Tests de génération des rapports de supervision.
- Tests d'intégration de la chaîne de traitement Python.
- Tests de détection des régressions logicielles.

## 23. Couverture du code

La couverture du module Python est mesurée avec Pytest-cov.

Résultats mesurés :

| Indicateur | Résultat |
|---|---|
| Tests validés lors de la mesure initiale | 19 |
| Couverture du module analyze.py | 97,62 % |
| Seuil minimal exigé | 90 % |
| Rapport de couverture HTML | Disponible localement |

### Exécution des tests

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements-dev.txt
    python -m pytest -v

### Mesure de la couverture

    python -m pytest --cov=scripts.analyze --cov-report=term-missing --cov-fail-under=90

### Génération du rapport HTML

    python -m pytest --cov=scripts.analyze --cov-report=html

## 24. Quality Gate

Les tests automatisés sont intégrés au pipeline GitHub Actions.

La construction des images Docker est conditionnée par :

- La réussite des tests Python.
- Une couverture minimale de 90 %.

Une régression volontaire du calcul de disponibilité a été
introduite sur une branche de test afin d'observer l'échec
du pipeline, puis corrigée pour rétablir son fonctionnement.

## 25. Protection du code source

La branche principale main est protégée par des règles
de validation des Pull Requests et des contrôles CI/CD.

## 26. Compétences développées

- Tests unitaires et tests d'intégration.
- Pytest et Pytest-cov.
- Analyse de la couverture du code.
- Détection des régressions logicielles.
- Quality Gate dans un pipeline CI/CD.
- Gestion des branches Git et des Pull Requests.
- Protection de la branche principale.
- Assurance qualité logicielle.
