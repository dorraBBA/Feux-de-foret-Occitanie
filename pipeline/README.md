# Pipeline de données

Les données passent par trois couches dans Supabase (PostgreSQL), de la plus brute à la plus prête pour Power BI.

| Couche | Rôle | Exemple | Règle |
|---|---|---|---|
| **Bronze** | Copie brute de la source, telle que reçue | `bronze.raw_rows`, `bronze.api_calls` | On n'y modifie jamais rien |
| **Silver** | Données nettoyées et typées | `silver.meteo_foret`, `silver.commune` | Dates en `date`, codes sur 2 ou 5 caractères, doublons supprimés |
| **Gold** | Vues prêtes pour les KPIs et Power BI | `gold.meteo_occitanie` | Lecture seule, filtrées sur Occitanie |

## Vue d'ensemble

```mermaid
flowchart LR
    A[Sources<br/>CSV, API, exports] -->|Python<br/>load_bronze.py| B[(Bronze<br/>brut)]
    B -->|SQL<br/>silver.refresh_*| C[(Silver<br/>nettoyé)]
    C -->|Vues SQL| D[(Gold<br/>KPIs)]
    D -->|Connecteur PostgreSQL| E[Power BI]
```

## Séquence d'un chargement

```mermaid
sequenceDiagram
    actor U as Utilisateur
    participant P as load_bronze.py
    participant S as Source (CSV ou API)
    participant B as Bronze
    participant Si as Silver
    participant G as Gold
    participant PB as Power BI

    U->>P: python pipeline/run_all.py
    P->>S: Télécharge le fichier ou appelle l'API
    S-->>P: Données brutes
    P->>B: Insère telles quelles (source, date, contenu)
    P->>Si: select silver.refresh_*()
    Si->>B: Lit le brut
    Si->>Si: Nettoie (dates, codes, doublons)
    Note over G: Vues SQL, aucune copie
    PB->>G: Lit les vues gold
    G->>Si: Lit les données nettoyées
    G-->>PB: Tables prêtes pour les KPIs
```

## Pourquoi trois couches

- **Bronze** garde la preuve de ce qu'on a reçu : on peut tout retraiter sans retélécharger.
- **Silver** corrige les formats une seule fois, au même endroit pour tout le monde.
- **Gold** calcule les KPIs en SQL, donc Power BI n'a plus qu'à afficher.

## Reproduire le résultat (une seule commande)

Prérequis : Docker, Python 3.10+ et accès à Internet. Aucun compte n'est nécessaire.

```powershell
docker compose up -d --wait          # base PostgreSQL + PostGIS locale (port 54322)
pip install -r pipeline/requirements.txt
python pipeline/run_all.py           # migrations, ingestion, silver, gold, contrôles
```

`run_all.py` enchaîne :

1. **Migrations** : applique `supabase/migrations/*.sql` non encore appliquées (suivi dans `public.schema_migrations`).
2. **Ingestion** : télécharge chaque source en bronze (météo, SDIS, communes, BD Forêt par API ou WFS ; carroyage DFCI téléchargé et extrait automatiquement), lit les exports BDIFF versionnés dans `pipeline/raw/`, puis nettoie en silver.
3. **Contrôles qualité** (`checks.py`) : volumes minimaux, doublons, valeurs hors bornes, cohérence des KPIs. Le script se termine en erreur si un contrôle échoue.
4. **Journal** : chaque étape est tracée dans `bronze.pipeline_runs`.

La commande peut être relancée sans doublon. Les vues gold utilisent des fenêtres de dates fixes (par exemple 2024-06-03 à 2025-12-31 pour le croisement feux et météo) : même si la Météo des forêts s'enrichit chaque jour, les KPIs restent identiques d'une exécution à l'autre.

Options : `--only meteo_foret` ou `--skip bdiff`. La BD Forêt est chargée depuis un instantané versionné (`pipeline/raw/bdforet_v2_occitanie.csv.gz`, déjà agrégé par commune) ; pour la régénérer depuis le WFS de l'IGN (environ 40 minutes) : `python pipeline/run_all.py --only bdforet_v2_wfs`. Pour viser un autre serveur (par exemple Supabase), renseigner `DATABASE_URL` dans `pipeline/.env` ou en variable d'environnement.

Pour consulter le résultat : `docker compose exec db psql -U postgres -d entrepot`, ou se connecter à `localhost:54322` (base `entrepot`, utilisateur et mot de passe `postgres`) depuis Power BI.

## Utilisation avancée

- Une seule source : `python pipeline/load_bronze.py meteo_foret`.
- Les sources sont listées dans `sources.yml`. Les migrations SQL sont dans `supabase/migrations/`.
- `.env.example` : modèle pour pointer vers Supabase (le fichier `.env` est ignoré par Git).
