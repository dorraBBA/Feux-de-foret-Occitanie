
# Spécification — [Occitanie]

Groupe : Occitanie classe 2 · V0.0.1 18-11-2026


## 1. La décision

Le commanditaire est le SDIS 31 (Haute-Garonne), pour la saison feux 2027.

Décision à éclairer : 
1) où concentrer les moyens de surveillance et de prévention,
2) à partir de quel niveau de la Météo des forêts déclencher le dispositif renforcé. 

Echéance : être prêt pour la saison 2027 


## 2. Les questions retenues

| N° | Question | Décision qu'elle éclaire | Proposée par |
|---|---|---|---|
| Q1 | Comment hiérarchiser les communes de Haute-Garonne selon leur niveau d'exposition aux départs de feu ? | Déterminer les communes prioritaires pour concentrer les moyens de prévention et de surveillance | Dorra |
| Q2 | Quel niveau de danger de la Météo des forêts permet de déclencher efficacement la surveillance renforcée en Occitanie ? | Définir le seuil de danger à partir duquel déclencher la surveillance renforcée | Ange |
| Q3 | Comment adapter la planification saisonnière des moyens de surveillance à l'évolution du risque d'incendie ? | Déterminer les périodes prioritaires et adapter la mobilisation des moyens humains et matériels | Mouad |


## 3. Toutes les questions 

| N° | Question | Décision qu'elle éclaire | Proposée par |
|---|---|---|---|
| A1 | Comment sont calculés les seuils actuels de déclenchement des dispositifs renforcés ? | Conserver ou ajuster le seuil actuel | Ange |
| A2 | Quelle superficie de forêt est perdue à chaque feu ? | Gravité des feux : renforcer la lutte ou la prévention | Ange |
| A3 | Combien de temps faut-il pour détecter les départs de feu dans la région ? | Renforcer ou maintenir la détection | Ange |
| D1 | Quelles zones de Haute-Garonne sont les plus exposées aux départs de feu ? | Où concentrer les moyens | Dorra |
| D2 | Quel est le lien entre le niveau de la Météo des forêts et les départs de feu réels ? | Utiliser l'indice pour anticiper ou le compléter | Dorra |
| D3 | Comment se comporte la Météo des forêts en Haute-Garonne par rapport à l'Occitanie et à la France ? | Organisation spécifique ou stratégie régionale | Dorra |
| M1 | À partir de quel niveau de danger observe-t-on une hausse nette des départs de feu en Occitanie ? | Niveau de déclenchement du dispositif renforcé | Mouad |
| M2 | Comment renforcer la surveillance à partir du niveau de danger ? | Organisation des patrouilles et de la détection | Mouad |
| M3 | Comment la fréquence mensuelle des départs de feu évolue-t-elle au cours de l'année ? | Effectifs et matériel par période | Mouad |


## 4. Les sources retenues

| Source | Fiche | Localisation (URL, API, fichier) | Mode de récupération | Champs utiles | Questions servies |
|---|---|---|---|---|---|
| BDIFF | `fiche-BDIFF.md` | Exports CSV en zip présents dans `pipeline/raw/` : 2015–2024 et 2025 | Fichiers versionnés dans le dépôt, chargés en Bronze | Champs de l'export, dont `Alerte`, `Département`, `Commune`, `Surface` (profil à confirmer) | A2, A3 (partiel), D1, D2, M3 |
| Météo des forêts, archives | `fiche-Archives-meteo-des-forets.md` | Archives annuelles 2024, 2025 et 2026, téléchargées depuis les URL définies dans `pipeline/sources.yml` | Téléchargement par la pipeline, à chaque exécution | `date`, `num_dep`, `nom_dep`, `niveau_j1`, `niveau_j2` | A1 (partiel), D2, D3, M1 |
| Météo des forêts, API | `fiche-météo_des_forêts.md` | API Météo des forêts (voir fiche) | Source envisagée ; non appelée par la pipeline actuelle | Niveaux de danger par département | D2, D3, M1 |
| Interventions SDIS | `fiche-Interventions-SDIS.md` | CSV data.gouv.fr, millésimes 2015 à 2024, listés dans `pipeline/sources.yml` | Téléchargement par la pipeline, à chaque exécution | `Numéro`, `Département`, `Année`, `Feux de végétations`, `Fausses alertes` | D1 (approximation), D2 (approximation), M3 (approximation) |
| Communes (référentiel utilisé actuellement) | — | API `geo.api.gouv.fr`, pour les 13 départements d'Occitanie | Appels API ; centres et surfaces des communes sont chargés en Bronze | Nom, code, centre, surface | D1, D3 (jointures) |
| Admin Express | `fiche-Admin-Express.md` | IGN, data.gouv.fr (mise à jour mensuelle) | Référentiel envisagé ; non chargé par la pipeline actuelle | Codes et limites des communes, départements, régions | D1, D3 (jointures) |
| BD Forêt V2 | `fiche-BD-Foret-V2.md` | Instantané agrégé par commune dans `pipeline/raw/bdforet_v2_occitanie.csv.gz`, généré depuis le WFS IGN | Instantané chargé par défaut ; WFS optionnel (environ 40 minutes) | Surfaces par commune, formation végétale et essence | A2 (rapporter les surfaces), D1 |
| Carroyage DFCI | — | Archive 7z data.gouv.fr ; URL dans `pipeline/sources.yml` | Téléchargement et extraction automatiques si le shapefile est absent | Mailles DFCI de 2 km | D1 |
| PDPFCI Haute-Garonne | `fiche-PDPFCI.md` | PDF de 102 pages (Haute-Garonne 2019–2029) | Source documentaire envisagée ; non ingérée par la pipeline actuelle | Mesures de prévention, zones à risque | A1, M2 (sous réserve de lecture) |
| Pyronear | `fiche-Images_de_départs_de_feux-SDIS-2024.md` | Jeu d'images sur data.gouv.fr | Source envisagée ; non ingérée par la pipeline actuelle | `date`, `camera`, `partner` | A3 (partiel) |

Les sources indiquées comme envisagées ou non ingérées restent des pistes d'analyse : elles ne sont pas incluses dans l'exécution reproductible décrite ci-dessous.

Sources écartées, avec la raison :

- Statistiques nationales des SDIS : PDF sans clé commune, non lus ; à réintégrer si la lecture montre des retours d'expérience utiles pour A3.
- EFFIS : indices européens (FWI) et surfaces brûlées, mais couverture France et licence non vérifiées ; second avis possible sur A2.
- NASA FIRMS : accès non vérifié, pas de surface ; ne répond à aucune question de façon vérifiée.
- Corine Land Cover : occupation des sols qui double BD Forêt V2 pour D1 ; fiche présente mais non retenue en V0.
- Sources du défi sans rapport direct avec les questions (BD TOPO, AROME / ARPEGE, etc.) : non retenues, car non nécessaires pour la V0. Les hypothèses les citent comme compléments possibles.


## 5. Les sources de référence

| Donnée | Sources concernées | Source de référence | Pourquoi |
|---|---|---|---|
| Départs de feu (date, commune) | BDIFF, Interventions SDIS, Pyronear, EFFIS | BDIFF | Un incendie par ligne avec date, heure et commune ; les autres sources sont agrégées ou partielles |
| Surface brûlée | BDIFF, EFFIS, BD Forêt V2 | BDIFF | Surface par incendie ; BD Forêt V2 sert seulement à rapporter à la surface forestière |
| Niveau de danger | Météo des forêts (archives et API), EFFIS | Météo des forêts | C'est l'indice utilisé par le SDIS ; EFFIS a une autre échelle |
| Limites départementales et communales | Admin Express, Interventions SDIS, BDIFF | Admin Express | Référentiel officiel IGN, sert aux jointures |
| Volume annuel de feux de végétation | Interventions SDIS, BDIFF | BDIFF (pour les feux de forêt), Interventions SDIS (pour les feux de végétation au sens large) | Définitions différentes : à ne pas additionner |


## 6. Les manques

Matrice complète : `docs/sources/matrice.md`

| Question | Ce qui manque | Décision | Ce que la décision coûte | Journal |
|---|---|---|---|---|
| A1 | Méthode et seuil du SDIS 31 | Collecter | Dépend de la réponse du SDIS 31 | Décision 002 |
| A2 | Colonne `Surface` de la BDIFF non vérifiée ; définitions différentes avant et après 2023 | Collecter | Temps de nettoyage ; surfaces non comparables entre périodes | Décision 003 |
| A3 | Heure d'arrivée des équipes : aucun délai réel de détection | Renoncer au délai réel, approximer avec `Alerte` | On mesure le moment de l'alerte, pas le délai | Décision 004 |
| D1 | Colonne `Commune` de la BDIFF non vérifiée dans le CSV | Collecter | Jointures et nettoyage ; feux non renseignés sous-estimés | Décision 005 |
| D2 | Archives météo seulement depuis juin 2024 | Approximer | 2 à 3 saisons ; association, pas causalité | Décision 006 |
| D3 | Aucun manque bloquant | Collecter | Période courte (2024–2026) | Décision 007 |
| M1 à M3 | Non confrontées aux sources | En attente de la matrice de Mouad | À définir | À saisir |

## 7. Les incohérences repérées et les transformations nécessaires

| Sources | Nature (format de date, unité, recouvrement, clé) | Exemple tiré du fichier | Transformation nécessaire |
|---|---|---|---|
| Météo des forêts 2024 / 2026 | Séparateur | `,` en 2024, `;` en 2026 | Lire chaque fichier avec son séparateur, puis unifier |
| Météo des forêts 2024 / 2026 | Clé département | `num_dep` = « 1 » en 2024, « 01 » en 2026 | Compléter sur 2 caractères |
| Météo des forêts | Format de date | Horodatage UTC avec heure | Convertir en date locale (Europe/Paris), garder la date du jour |
| Interventions SDIS | Encodage et nombres | Latin-1 ; milliers avec espace | Lire en Latin-1, retirer les espaces des nombres |
| Interventions SDIS | Clé / nom de région | Noms de région différents avant 2016 | Joindre sur `Numéro`, pas sur le nom |
| Interventions SDIS / BDIFF | Définition | `Feux de végétations` mélange feux d'herbe et de forêt, BDIFF = feux de forêt | Ne pas additionner ; documenter dans le glossaire |
| BDIFF | Unité / définition de surface | Définition différente avant 2023 et en aire méditerranéenne (11, 30, 34, 48, 66) | Colonne « période de définition » et indicateur d'aire |
| BDIFF / data.gouv.fr | Recouvrement de période | Fiche : 2006 à 2025 ; data.gouv.fr : 2006 à 2022 | Confirmer sur l'export ; retenir l'export officiel |
| Météo des forêts / BDIFF | Recouvrement | Météo depuis juin 2024 ; BDIFF depuis 2006 | Croiser sur 2024 à 2026 seulement |
| BDIFF / Admin Express | Clé commune | Code commune INSEE vs nom (à vérifier dans l'export) | Joindre sur le code INSEE ; recoder les fusions de communes |


## 8. Conformité

| Champ | Source | Question qui le justifie | Décision (garder, pseudonymiser, écarter) | Technique |
|---|---|---|---|---|
| `Commune` | BDIFF | D1 | Garder | Aucune : donnée publique non personnelle |
| `Alerte` (date et heure) | BDIFF | A3, D2 | Garder | Aucune |
| `Nature` (cause) | BDIFF | Aucune question retenue | Écarter en Silver | Ne pas charger la colonne dans les tables d'analyse |
| `camera`, `partner` | Pyronear | A3 | Garder | Aucune : identifiants de caméras |
| Images | Pyronear | Aucune | Écarter | Ne pas stocker les images, seulement les métadonnées |
| Autres champs | Météo des forêts, Interventions SDIS, Admin Express, BD Forêt V2 | Questions D1 à D3 | Garder | Aucune : données agrégées ou géographiques |

Risque de ré-identification par croisement : faible, aucune donnée nominative. Une petite commune croisée avec la date, l'heure et la cause d'un feu pourrait toutefois désigner un événement précis ou une personne ; d'où le retrait de `Nature` et l'agrégation par mois ou par zone en restitution. À confirmer en groupe.


## 9. Historisation

| Source | Ce qui change dans le temps | Exemple | Ce que l'on garde |
|---|---|---|---|
| BDIFF | Campagne annuelle validée de décembre à avril N+1 ; corrections possibles | Données partielles de l'année N-1 | Chaque export daté (une copie par date de téléchargement) |
| Météo des forêts | Un fichier annuel, saison de juin à octobre ; nouveau fichier chaque année | 2024 du 3 juin au 30 septembre ; 2026 du 28 mai au 5 octobre | Tous les fichiers annuels ; réponses de l'API conservées chaque jour |
| Interventions SDIS | Un CSV par année, noms de région différents avant 2016 | `interventions2014.csv` vs `interventions2024.csv` | Tous les millésimes, clé `Numéro` |
| Admin Express | Mise à jour mensuelle, fusions de communes | Éditions depuis 2017 | L'édition utilisée, avec sa date |
| BD Forêt V2 | Millésimes 2007 à 2018 | Millésime par département | Le millésime utilisé |

État de la pipeline : les exports BDIFF et l'instantané BD Forêt sont versionnés dans le dépôt. Les archives météo et les CSV SDIS sont récupérés en ligne à chaque exécution ; les lignes Bronze portant le même nom de fichier sont remplacées, les versions précédentes ne sont donc pas historisées. Les réponses de l'API des communes sont conservées dans `bronze.api_calls` avec leur URL et une empreinte du contenu. Le carroyage DFCI est téléchargé localement s'il est absent.


## 10. Entrées attendues et qualité

Exigences pour l'analyse et état des entrées réellement chargées :

| Source | Champs requis | Champs pouvant être vides (raison) | Clé et grain | Référentiel attendu | Période attendue |
|---|---|---|---|---|---|
| BDIFF | `Alerte`, `Département`, `Commune`, `Surface` | `Surface` pour les données partielles ou non valides | Un incendie, identifiant à confirmer | Code commune (référentiel à confirmer) | Exports chargés : 2015 à 2025 ; l'attendu 2006 à N-1 n'est pas couvert |
| Météo des forêts (archives) | `date`, `num_dep`, `niveau_j1` | `niveau_j2` en fin de saison (à confirmer) | Un département par jour | 96 départements attendus dans la règle cible | Archives chargées : 2024 à 2026 ; croisement Gold limité au 2024-06-03–2025-12-31 |
| Interventions SDIS | `Numéro`, `Département`, `Année`, `Feux de végétations` | Aucun attendu | Un service d'incendie par année | Départements | CSV chargés : 2015 à 2024 ; l'attendu 2008 à 2024 n'est pas couvert |
| Communes (API geo.api.gouv.fr) | `nom`, `code`, `centre`, `surface` | Selon la réponse API | Une commune, pour 13 départements d'Occitanie | API geo.api.gouv.fr | Réponse récupérée à chaque exécution |
| BD Forêt V2 | Code commune, formation, essence, surfaces agrégées | Essence | Une commune et une formation | Instantané versionné dans le dépôt | Instantané actuel ; régénération WFS optionnelle |
| Carroyage DFCI | Géométrie et nom de maille | — | Une maille | Limite régionale récupérée via WFS si nécessaire | Archive téléchargée si absente |
| Pyronear (hors pipeline) | `date`, `camera`, `partner` | `partner` (à vérifier) | Une image | — | 2024 |
| PDPFCI (hors pipeline) | Document unique | — | Un document | — | 2019 à 2029 |

Profil cible de chaque source : taux de remplissage des champs requis, entités présentes comparées au référentiel et bornes des dates. Les chiffres déjà vérifiés sont des constats sur les fichiers étudiés, pas des contrôles exécutés automatiquement par la pipeline. Le profil de la BDIFF reste à produire.

Règles de qualité cibles (trois au minimum, sur deux niveaux de complétude et une autre dimension) :

| N° | Source | Niveau ou dimension | Sélecteur | Prédicat | Seuil (et sa justification) | Décision (bloquer, alerter, tolérer) |
|---|---|---|---|---|---|---|
| R1 | Météo des forêts | Complétude des entités | Chaque jour de saison | Les 96 départements sont présents | 100 % : D3 compare les territoires | Bloquer |
| R2 | Météo des forêts | Complétude des valeurs | Colonne `niveau_j1` | Non vide et entre 1 et 4 | 99 % : un jour sans niveau fausse D2 | Alerter |
| R3 | BDIFF | Complétude des valeurs | Colonnes `Alerte`, `Commune`, `Surface` | Non vides | 95 % : en dessous, D1 et A2 sont biaisées | Alerter |
| R4 | BDIFF | Cohérence (autre dimension) | Colonne `Commune` | Le code existe dans Admin Express | 98 % : jointure nécessaire à D1 | Alerter |
| R5 | Interventions SDIS | Validité | Colonne `Feux de végétations` | Entier positif ou nul | 100 % | Bloquer |
| R6 | Météo des forêts, BDIFF | Fraîcheur et période | Date | Dates dans l'intervalle attendu (2024 à 2026 pour la météo) | 100 % | Bloquer |

Les seuils R1 à R6 sont des propositions de la V0 ; ils ne sont pas tous implémentés dans `pipeline/checks.py`. Les contrôles actuellement exécutés portent sur des volumes minimaux (météo ≥ 30 000 lignes, 13 départements et ≥ 4 400 communes, incendies ≥ 30 000, carroyage ≥ 18 000, interventions SDIS ≥ 900, forêt ≥ 4 000 communes, Gold : 4 niveaux de danger, 20 lignes de saisonnalité et ≥ 580 communes de Haute-Garonne), des doublons, les valeurs renseignées de niveau météo hors intervalle 1–4, les dates d'alerte vides, les taux hors 0–100 % et la croissance du taux de feux selon le danger. Un contrôle en échec fait échouer la pipeline. Ces tests ne remplacent pas R1–R6 : en particulier, les taux de complétude de 99 %, 95 % et 98 %, la présence de 96 départements chaque jour et la validité SDIS à 100 % ne sont pas vérifiés par le code actuel.

Ce que ces indicateurs de qualité ne permettent pas d'affirmer : qu'un feu non déclaré est absent des données (l'exhaustivité de la BDIFF avant 2020 hors aire méditerranéenne est mise en garde par l'éditeur), ni que les surfaces sont exactes (estimées ou mesurées), ni que les niveaux de danger correspondent au seuil réellement appliqué par le SDIS 31.


## 11. Architecture

Schéma dans `docs/architecture.md`

| Couche | Rôle | Contenu envisagé | Outil | Questions servies | Fréquence de mise à jour |
|---|---|---|---|---|---|
| Sources | Ce que vous recevez, tel quel | Sources chargées : BDIFF, archives Météo des forêts, interventions SDIS, communes via geo.api.gouv.fr, instantané BD Forêt V2, carroyage DFCI. Admin Express, Pyronear et PDPFCI ne sont pas chargés par la pipeline actuelle. | Fichiers versionnés, URLs data.gouv.fr/Météo-France, API geo.api.gouv.fr, WFS IGN optionnel | Indicateurs disponibles dans le code | Téléchargements à chaque exécution pour les sources en ligne |
| Données brutes (Bronze) | Contenu source chargé sans transformation ; les versions de fichiers homonymes ne sont pas toutes conservées | Fichiers : une ligne JSON par enregistrement (`bronze.raw_rows`) ; réponses API : une ligne par contenu distinct (`bronze.api_calls`, avec URL et date) | Python (`pipeline/load_bronze.py`), PostgreSQL | Sources configurées | À chaque exécution de la pipeline |
| Données nettoyées (Silver) | Types, formats, doublons, valeurs manquantes traitées | Tables `silver.*` : séparateurs, encodage, `num_dep`, dates UTC vers date, géométries PostGIS | SQL (fonctions `silver.refresh_*`) | Toutes | À chaque nouveau Bronze |
| Données prêtes pour l'analyse (Gold) | Ce que lisent les indicateurs | Vues `gold.kpi_*` : feux par commune, par niveau de danger, saisonnalité, jours de surveillance renforcée | Vues SQL PostgreSQL / PostGIS | D1 à D3, M1, M3 | Calculées à la lecture |
| Restitution | Ce que lit le commanditaire | Tableaux de bord, cartes, synthèses | Power BI (connecteur PostgreSQL) | Toutes | À chaque livraison |

Hypothèses :

- Architecture Bronze / Silver / Gold sur **PostgreSQL + PostGIS**, orchestrée par Python, avec Power BI en restitution : choix du groupe (journal des décisions). Elle remplace l'hypothèse initiale DuckDB / Parquet.
- Deux déploiements du même code : **Supabase** (entrepôt en ligne du groupe, utilisé par le tableau de bord) et **Docker** (reproduction par l'enseignante, sans compte).
- Migrations SQL versionnées dans `supabase/migrations/`, appliquées dans l'ordre par la pipeline.
- dbt : écarté, les vues SQL versionnées suffisent.

### Reproduction par l'enseignante

Prérequis : Docker Desktop avec Docker Compose, Python 3.10 ou plus, accès à Internet et port local 54322 disponible. Sous Windows PowerShell, depuis la racine du dépôt (le lanceur `py` doit désigner un Python 3.10 ou plus) :

```powershell
docker compose up -d --wait
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r pipeline\requirements.txt
.\.venv\Scripts\python.exe pipeline\run_all.py
```

Les dépendances de `pipeline/requirements.txt` ne sont pas épinglées ; cette procédure relance le pipeline, mais ne garantit pas à elle seule une reproduction bit à bit de l'environnement Python.

`pipeline/run_all.py` est le point d'entrée unique :

1. applique les migrations non encore appliquées (suivi dans `public.schema_migrations`) ;
2. ingère les sources configurées en Bronze, puis nettoie en Silver ; les exports BDIFF et l'instantané agrégé de la BD Forêt V2 sont versionnés dans `pipeline/raw/`, les archives météo et les CSV SDIS sont téléchargés en ligne, les communes viennent de geo.api.gouv.fr et le carroyage DFCI est téléchargé s'il est absent. La source WFS BD Forêt est optionnelle et n'est pas chargée par défaut ;
3. exécute les contrôles qualité (`pipeline/checks.py`) et échoue si l'un d'eux ne passe pas ;
4. journalise chaque étape dans `bronze.pipeline_runs`.

Les vues Gold du croisement feux/météo utilisent une fenêtre fixe du 2024-06-03 au 2025-12-31. Cela stabilise la période analysée, mais ne garantit pas des résultats identiques si les sources en ligne changent : leurs versions précédentes ne sont pas toutes archivées. Pour une reproduction stricte, il faudra figer les fichiers téléchargés (ou leurs empreintes et versions) et épingler les dépendances. Détail et options dans `pipeline/README.md`.


## 12. Contraintes

| Contrainte | Comment l'architecture la respecte |
|---|---|
| Outils gratuits uniquement | Python, PostgreSQL + PostGIS (Docker ou Supabase offre gratuite), Git/GitHub sont gratuits ; Power BI Desktop est gratuit |
| Conserver les données brutes | Les données chargées sont conservées en Bronze, mais les nouvelles versions de CSV homonymes remplacent les précédentes ; les réponses API distinctes sont conservées avec URL et date |
| Pouvoir retraiter sans rappeler les API | Silver et Gold se reconstruisent depuis les données présentes en Bronze ; toutefois, les CSV récupérés en ligne remplacent les lignes de même nom et leurs anciennes versions ne sont pas conservées |
| Reproductibilité par l'enseignante | Voir les commandes PowerShell de la section 11 : Docker Compose, environnement Python, migrations, ingestion et contrôles ; les vues Gold utilisent des fenêtres de dates fixes |
| Données incomplètes | Règles R1 à R6 ; décisions collecter / approximer / renoncer au journal ; limites déclarées en section 14 |
| Accès à une source limité ou interrompu | Dernière version en Bronze ; script de téléchargement relançable ; source de secours (EFFIS) possible |


## 13. Planning de réalisation

| Jalon | Couche | Responsable | Date | Preuve qu'il est atteint |
|---|---|---|---|---|
| J1 Ingestion des sources en Bronze | Données brutes | à définir | à définir | Fichiers présents avec date de téléchargement |
| J2 Ouverture de l'export BDIFF et profil | Données brutes | Ange | à définir | Rapport de profil (colonnes, taux de remplissage, bornes) |
| J3 Tables Silver (Météo des forêts, SDIS, BDIFF) | Données nettoyées | à définir | à définir | Tables PostgreSQL chargées et règles R1 à R6 vérifiées |
| J4 Jointures (Admin Express, feux et niveaux de danger) | Données consolidées | à définir | à définir | Table feux × niveau de danger |
| J5 Tables Gold (D1 à D3, A2) | Prêtes pour l'analyse | à définir | à définir | Tables d'indicateurs prêtes |
| J6 Restitution | Restitution | à définir | à définir | Tableau de bord ou notebook |

Exemple de preuve : une table qui se charge, un test qui passe, une table prête pour l'analyse.
Ce qui est prévu pendant les trois semaines sans cours : à définir en groupe (ingestion et profils J1, J2 ; matrice de Mouad ; demande au SDIS 31 pour A1).


## 14. Glossaire

Lien : `docs/Glossaire.md` · Nombre de termes : à compter · Termes encore « à vérifier » : feu de forêt, fausse alerte, date d'alerte, surface brûlée (divergences entre BDIFF, SDIS et EFFIS).


## 15. Limites connues

Ce que cette spécification ne permettra pas de dire au commanditaire, et pourquoi :

- Le seuil réel du SDIS 31 et ses coûts : aucune source ouverte ne les donne (A1).
- Le délai de détection réel : seule l'heure d'alerte au CODIS existe, pas l'arrivée des équipes (A3).
- Une relation causale entre niveau de danger et départs de feu : historique commun de 2 à 3 saisons (D2, M1).
- Les feux non déclarés ou mal renseignés, surtout avant 2020 hors aire méditerranéenne (D1, A2).
- Des surfaces comparables sur toute la période : définitions différentes avant et après 2023.
- Les questions M1 à M3 n'ont pas été confrontées aux sources ; leur couverture est donc non établie.
