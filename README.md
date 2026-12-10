# Feux de forêt — Occitanie

Projet d'aide à la décision réalisé pour le **SDIS 31 (Haute-Garonne)** en vue de préparer la saison feux 2027.

L'objectif est d'éclairer trois décisions :

1. quelles communes prioriser pour la prévention et la surveillance ;
2. à partir de quel niveau de danger météorologique renforcer la surveillance ;
3. quels mois mobiliser davantage les moyens humains et matériels.

## Équipe

| Rôle | Responsable |
|---|---|
| Chef de projet et responsable des sources | Dorra Boucharbia |
| Responsable qualité et conformité | Mouad Arahal |
| Responsable pipeline et modèle | Ange Samuel Brou |

## Décisions étudiées

### Objectif 1 — Ciblage territorial

Hiérarchiser les communes de Haute-Garonne selon les départs de feu enregistrés sur 2016–2025.
La cible vise une couverture d'au moins **50 % des départs de feu** et **30 % de la surface forestière départementale**.

### Objectif 2 — Seuil météorologique

Comparer les niveaux de danger J+1 de la Météo des forêts afin d'identifier le déclencheur de surveillance renforcée le plus efficace.
La cible est de couvrir au moins **80 % des départs de feu** tout en mobilisant le dispositif sur au plus **40 % des journées-département** observées.

### Objectif 3 — Planification saisonnière

Construire un calendrier saisonnier à partir des départs de feu de 2020 à 2025 et des niveaux de danger observés depuis 2024.
La cible vise au moins **80 % de couverture des départs de feu** et **90 % des journées-département à danger élevé**.

## Résultats attendus

- une cartographie des communes les plus exposées ;
- une recommandation sur le seuil de danger à partir duquel renforcer la surveillance ;
- un calendrier des périodes prioritaires ;
- des indicateurs, cartes et analyses réutilisables pour le SDIS 31.

Les résultats sont des indicateurs d'aide à la décision. Ils ne constituent pas des consignes opérationnelles.

## Architecture

```mermaid
flowchart LR
    A[Sources publiques<br/>BDIFF, météo, SDIS, communes, BD Forêt] --> B[Python<br/>Ingestion]
    B --> C[(Bronze<br/>Données brutes)]
    C --> D[(Silver<br/>Nettoyage SQL)]
    D --> E[(Gold<br/>Vues KPI)]
    E --> F[Power BI]
    E --> G[Streamlit]
```

| Couche | Contenu | Outils |
|---|---|---|
| Sources | BDIFF, archives Météo des forêts, interventions SDIS, communes, instantané BD Forêt V2 et carroyage DFCI | Fichiers versionnés, URLs et API |
| Bronze | Copie des données reçues sans transformation | PostgreSQL, Python |
| Silver | Nettoyage, typage, normalisation des dates, clés et doublons | SQL PostgreSQL/PostGIS |
| Gold | Vues prêtes pour les indicateurs et les cartes | SQL PostgreSQL/PostGIS |
| Restitution | Tableaux de bord, cartes et modèles décisionnels | Power BI, Streamlit |

Le détail technique est disponible dans [docs/architecture.md](docs/architecture.md) et [pipeline/README.md](pipeline/README.md).

## Sources de données

- **BDIFF** : départs de feu, dates, communes et surfaces ;
- **Météo des forêts** : niveaux de danger J+1 et J+2 par département ;
- **Interventions SDIS** : statistiques annuelles des interventions ;
- **API geo.api.gouv.fr** : communes et surfaces des 13 départements d'Occitanie ;
- **BD Forêt® V2** : surfaces forestières agrégées par commune ;
- **Carroyage DFCI** : mailles géographiques de 2 km.

Les exports BDIFF sont versionnés dans `pipeline/raw/`. Les autres sources téléchargées sont configurées dans [pipeline/sources.yml](pipeline/sources.yml).
L'inventaire, les fiches détaillées et les choix de conformité sont dans [docs/sources/](docs/sources/).

## Installation

Prérequis :

- Docker Desktop ;
- Python 3.10 ou supérieur ;
- accès Internet pour les sources téléchargées ;
- Power BI Desktop pour ouvrir les fichiers `.pbix` sous Windows.

Créer éventuellement un environnement virtuel :

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r pipeline/requirements.txt
```

## Lancer la base et le pipeline

Depuis la racine du dépôt :

```powershell
docker compose up -d --wait
python pipeline/run_all.py
```

Cette commande :

1. démarre PostgreSQL/PostGIS sur `localhost:54322` ;
2. applique les migrations SQL ;
3. charge les sources Bronze ;
4. construit les tables Silver ;
5. prépare les vues Gold ;
6. exécute les contrôles qualité.

La base locale utilise :

| Paramètre | Valeur |
|---|---|
| Hôte | `localhost` |
| Port | `54322` |
| Base | `entrepot` |
| Utilisateur | `postgres` |
| Mot de passe | `postgres` |

Connexion directe :

```powershell
docker compose exec db psql -U postgres -d entrepot
```

Options utiles :

```powershell
python pipeline/run_all.py --only meteo_foret
python pipeline/run_all.py --skip bdiff
python pipeline/run_all.py --only bdforet_v2_wfs
```

La pipeline peut être relancée sans doublons. Pour cibler une autre base PostgreSQL, renseigner `DATABASE_URL` ou `SUPABASE_DB_URL`.

## Restitution

### Application Streamlit

Le script [streamlit_app.py](streamlit_app.py) permet d'importer un fichier CSV ou Excel et de valider les indicateurs par commune, seuil J+1 et calendrier saisonnier.

```powershell
python -m pip install streamlit pandas numpy plotly openpyxl
streamlit run streamlit_app.py
```

### Modèles Power BI

Les livrables Power BI se trouvent dans [Data VIZ/](Data%20VIZ/) :

- [MD5_parcours_ANGE.pbix](Data%20VIZ/MD5_parcours_ANGE.pbix) ;
- [Dashboard_Analyse.html](Data%20VIZ/Dashboard_Analyse.html) ;
- [Dashboard_decisionel.html](Data%20VIZ/Dashboard_decisionel.html) ;
- [README_MODELE.md](Data%20VIZ/README_MODELE.md).

## Organisation du dépôt

```text
pipeline/       Ingestion Bronze, transformations et contrôles qualité
supabase/       Migrations PostgreSQL/PostGIS
Data VIZ/       Modèles et restitutions Power BI
docs/           Spécifications, architecture, décisions et sources
kpi/            Définitions des indicateurs et recommandations
streamlit_app.py Application de validation des KPI
docker-compose.yml Base PostgreSQL/PostGIS locale
```

## Documentation

- [Spécifications du projet](docs/analyse/Spectifications.md)
- [Objectifs SMART](docs/analyse/objectifs.md)
- [Architecture détaillée](docs/architecture.md)
- [Pipeline reproductible](pipeline/README.md)
- [Glossaire](docs/Glossaire.md)
- [Journal des décisions](docs/journal-des-decisions.md)
- [Modèle Power BI](Data%20VIZ/README_MODELE.md)

## Qualité et limites

Les contrôles automatisés vérifient notamment les volumes, les doublons, les niveaux météo hors bornes 1–4, les dates d'alerte, les taux hors bornes et la cohérence générale des KPI.

Limites principales :

- les archives météo disponibles commencent en juin 2024 ;
- les périodes et définitions de la BDIFF peuvent varier ;
- les surfaces sont des estimations ou des mesures selon les sources ;
- les archives ne permettent pas d'établir à elles seules une causalité ;
- les points d'appui ne sont pas encore intégrés faute d'une source géographique fiable ;
- certaines sources restent documentées mais ne sont pas chargées par la pipeline actuelle.
