# Prévenir et détecter les feux de forêt · Occitanie

**Commanditaire :** SDIS 31 (Haute-Garonne)

**Décision :** préparer la saison feux 2027

**Périmètre :** Occitanie

## Membres de l'équipe

| Rôle | Responsable |
|---|---|
| Chef de projet et responsable des sources | Dorra Boucharbia |
| Responsable qualité et conformité | Mouad Arahal |
| Responsable pipeline et modèle | Ange Samuel Brou |

## Décision étudiée

Le tableau de bord aide le SDIS 31 à :

1. hiérarchiser les communes de Haute-Garonne selon les départs de feu ;
2. identifier le seuil de danger météorologique à partir duquel renforcer la surveillance ;
3. adapter la planification saisonnière des moyens de surveillance.

Les résultats sont des indicateurs d'aide à la décision et ne constituent pas des consignes opérationnelles.

## Livrables

| Livrable | Description |
|---|---|
| `MD5_parcours_ANGE.pbix` | Modèle Power BI principal |
| `Dashboard_Analyse.html` | Restitution interactive d'analyse |
| `Dashboard_decisionel.html` | Restitution orientée décision |
| `Rendu_cadrage_technique.md` | Cadrage technique du projet |
| `Fiches_projet_a_remplir.pdf` | Fiches de cadrage |

## Sources

Les principales données exploitées sont :

- BDIFF : départs de feu, dates, communes et surfaces ;
- Météo des forêts : niveaux de danger J+1 et J+2 par département ;
- Interventions SDIS : statistiques annuelles ;
- API geo.api.gouv.fr : communes et centres géographiques ;
- BD Forêt® V2 : surfaces forestières par commune ;
- Carroyage DFCI : mailles géographiques de 2 km.

La documentation des sources est disponible dans [`../docs/sources/`](../docs/sources/).
La liste des sources et leurs modes de récupération est configurée dans [`../pipeline/sources.yml`](../pipeline/sources.yml).

## Indicateurs

Les définitions détaillées des indicateurs sont disponibles dans [`../kpi/`](../kpi/).

Principaux indicateurs :

- nombre de départs de feu par commune ;
- taux de couverture des départs de feu ;
- surface forestière couverte ;
- répartition des feux selon le niveau de danger ;
- taux de capture des départs de feu ;
- taux de mobilisation des journées-département ;
- saisonnalité mensuelle des départs de feu ;
- comparaison Haute-Garonne, Occitanie et France métropolitaine.

## Architecture

```mermaid
flowchart LR
    A[Sources publiques] --> B[Python<br/>Ingestion]
    B --> C[(Bronze)]
    C --> D[(Silver)]
    D --> E[(Gold<br/>Vues KPI)]
    E --> F[Power BI]
    E --> G[Dashboard HTML]
```

- **Bronze** : données reçues sans transformation ;
- **Silver** : données nettoyées, typées et normalisées ;
- **Gold** : vues prêtes pour les KPI et les cartes ;
- **Restitution** : tableaux de bord Power BI ou HTML.

Le détail de l'architecture est disponible dans [`../docs/architecture.md`](../docs/architecture.md).

## Reproduire le pipeline

Prérequis : Docker Desktop, Python 3.10+, accès Internet et Power BI Desktop sous Windows.

Depuis la racine du projet :

```powershell
docker compose up -d --wait
python -m pip install -r pipeline/requirements.txt
python pipeline/run_all.py
```

La base locale est accessible sur :

| Paramètre | Valeur |
|---|---|
| Hôte | `localhost` |
| Port | `54322` |
| Base | `entrepot` |
| Utilisateur | `postgres` |
| Mot de passe | `postgres` |

Pour se connecter directement :

```powershell
docker compose exec db psql -U postgres -d entrepot
```

Pour ouvrir le tableau de bord Streamlit :

```powershell
python -m pip install streamlit pandas numpy plotly openpyxl
streamlit run streamlit_app.py
```

Pour ouvrir le modèle Power BI, lancer Power BI Desktop puis ouvrir `MD5_parcours_ANGE.pbix`.

## Qualité des données

La pipeline vérifie notamment :

- les volumes minimaux attendus ;
- les doublons ;
- les niveaux météo hors intervalle 1–4 ;
- les dates d'alerte ;
- les taux hors bornes ;
- la cohérence générale des indicateurs.

Une erreur importante bloque la pipeline. Les seuils détaillés sont documentés dans [`../docs/analyse/Spectifications.md`](../docs/analyse/Spectifications.md).

## Limites

- les archives météo disponibles commencent en juin 2024 ;
- les périodes couvertes et les définitions de la BDIFF peuvent varier ;
- les surfaces brûlées sont estimées ou mesurées selon les données disponibles ;
- les archives météo ne permettent pas à elles seules d'établir une causalité ;
- le croisement actuel reste limité à une période commune aux sources ;
- les points d'appui ne sont pas intégrés faute d'une source géographique vérifiée ;
- les résultats doivent être interprétés avec les marges d'incertitude des sources.
