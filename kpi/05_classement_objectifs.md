# Classement des objectifs

Objectifs SMART : `docs/analyse/objectifs.md`. Fiches des indicateurs : `02_fiches_indicateurs.md`. Données d'évaluation de l'impact issues des vues gold (`supabase/migrations/0007` et `0008`).

## Étape 1 : élimination ou report selon la donnée disponible

| Objectif | Question | Donnée | Verdict |
|---|---|---|---|
| 1. Optimiser le ciblage territorial des actions de prévention et de surveillance | D1 | BDIFF, BD Forêt, communes : chargées | Retenu |
| 2. Optimiser le seuil de déclenchement de la surveillance météorologique | D2 | BDIFF, Météo des forêts : chargées, croisement du 2024-06-03 au 2025-12-31 | Retenu |
| 3. Optimiser la planification saisonnière des moyens de surveillance | D3 | BDIFF, Météo des forêts : chargées pour l'Occitanie | Retenu, périmètre limité à la Haute-Garonne et à l'Occitanie |
| 4. Optimiser la couverture géographique des moyens de prévention et de surveillance | A1, A3 (à confirmer) | Aucune source de points d'appui (décision 008) | **Reporté** |

## Étape 2 : matrice impact et coût

Cotation : faible, moyen, élevé.

Impact : contribution de l'objectif à la prise de décision concernant le ciblage territorial, le déclenchement de la surveillance renforcée, la planification saisonnière et la couverture géographique des moyens.

Coût : jours de travail restants, mesure et maintenance comprises. Aucune division de l'un par l'autre.

| Objectif | Impact | Coût | Risque | Dépendance | Statut du bénéfice |
|---|---|---|---|---|---|
| 2 | Élevé : déterminer un seuil permettant de capter au moins 80 % des départs de feu tout en limitant la mobilisation prévisionnelle à 40 % des journées-départements (KPI 2.1 et 2.2) | Faible : données et vues gold disponibles comme base de calcul | Moyen : période d'observation inférieure à 2 ans | Aucune donnée supplémentaire nécessaire identifiée | Estimé |
| 3 | Moyen : définir un calendrier de surveillance couvrant au moins 80 % des départs de feu et 90 % des journées à danger élevé (KPI 3.1 et 3.2) | Faible : données et vues gold disponibles comme base de calcul | Moyen : 2 saisons météorologiques disponibles | Périmètre limité à la Haute-Garonne et à l'Occitanie | Estimé |
| 1 | Moyen : identifier les 10 communes prioritaires visant à concentrer au moins 50 % des départs de feu et à couvrir au moins 30 % de la surface forestière départementale (KPI 1.1 et 1.2) | Faible : données et vues gold disponibles comme base de calcul | Élevé : faible nombre de départs de feu par commune | Aucune donnée supplémentaire nécessaire identifiée | Hypothèse |
| 4 | Élevé : viser une couverture géographique d'au moins 90 % des départs de feu historiques dans un rayon de 10 km autour des points d'appui (KPI 4.1) | Élevé : identifier et intégrer une source géographique | Élevé : disponibilité et précision des données | Source absente, partenaire externe | Hypothèse |

## Étape 3 : classement

| Rang | Objectif | Question | Motif |
|---|---|---|---|
| 1 | 2 | D2 | Impact décisionnel élevé, coût estimé faible et données disponibles. Permet de déterminer un seuil de surveillance adapté. Dossier de ROI : `06_roi.md` |
| 2 | 3 | D3 | Complète l'objectif 2 en déterminant les périodes prioritaires de surveillance, avec un coût estimé faible |
| 3 | 1 | D1 | Permet d'orienter les actions de prévention et de surveillance vers les communes prioritaires |
| Reporté | 4 | A1, A3 | Nécessite une source géographique fiable des points d'appui |

## Ce qu'on abandonne ou reporte

| Objectif | Ce qu'on perd | Pourquoi | Ce que ça coûte |
|---|---|---|---|
| 4 (reporté) | Évaluer la couverture géographique des points d'appui et proposer des mesures de renforcement | Absence de source fiable des points d'appui ; proxy du carroyage DFCI non discriminant | La recommandation précise où et quand renforcer la surveillance, mais pas la répartition des moyens. Journal : décision 008 |
| 3 (périmètre réduit) | Comparaison avec la France métropolitaine | Seules les données d'Occitanie sont chargées | Analyse limitée à l'échelle départementale et régionale. Journal : décision 010 |
| 1 (rang 3) | Priorité de réalisation, sans abandon de l'objectif | Faible volume de départs de feu par commune | Interprétation prudente du ciblage territorial. Journal : décision 009 |

## Réserves

- Les cibles de performance des KPI sont des hypothèses de travail à valider avec le SDIS 31.
- Les bénéfices monétaires des objectifs 1 et 4 restent hypothétiques.
- Les KPI principaux et secondaires doivent être interprétés conjointement pour chaque objectif.
- Les résultats historiques permettent d'orienter les décisions de prévention et de surveillance.
- Le KPI 4.1 mesure une couverture géographique potentielle et non une couverture opérationnelle réelle.
- Le classement repose sur l'impact décisionnel, le coût estimé, la disponibilité des données et la robustesse des indicateurs.
