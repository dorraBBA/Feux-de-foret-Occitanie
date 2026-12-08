# Classement des objectifs

Objectifs : `docs/analyse/objectifs.md`. Fiches des indicateurs : `02_fiches_indicateurs.md`. Chiffres de l'impact tirés des vues gold (`supabase/migrations/0007` et `0008`).

## Étape 1 : élimination ou report selon la donnée disponible

| Objectif | Question | Donnée | Verdict |
|---|---|---|---|
| 1. Zones les plus exposées | D1 | BDIFF, BD Forêt, communes : chargées | Retenu |
| 2. Lien danger et départs de feu | D2 | BDIFF, Météo des forêts : chargées, croisement 2024-06-03 à 2025-12-31 | Retenu |
| 3. Évolution spatio-temporelle | D3 | BDIFF, Météo : chargées ; **France entière non chargée** (Occitanie seulement) | Retenu, périmètre réduit à Haute-Garonne et Occitanie |
| 4. Moyens de surveillance | A1, A3 (à confirmer) | Aucune source de points d'appui (décision 008) | **Reporté** |

## Étape 2 : matrice impact et coût

Cotation : faible, moyen, élevé. Impact : effet sur la décision de la commande (seuil de déclenchement et zones d'appui). Coût : jours de travail restants, mesure et maintenance comprises. Aucune division de l'un par l'autre.

| Objectif | Impact | Coût | Risque | Dépendance | Statut du bénéfice |
|---|---|---|---|---|---|
| 2 | Élevé : répond directement à « à partir de quel niveau déclencher le dispositif renforcé ». Occitanie : 0,04 feu par jour-département au niveau 1, 0,35 au niveau 2, 0,80 au niveau 3 (KPI 2.1) | Faible : vues KPI 2.1 et 2.2 déjà en base | Moyen : fenêtre de moins de 2 ans, 8 jours seulement au niveau 4 | Aucune donnée manquante | Estimé (chiffres sourcés), bénéfice monétaire en hypothèse |
| 3 | Moyen : indique les mois à renforcer (août : 23 % des feux en Occitanie, 34 % en Haute-Garonne, KPI 3.1) | Faible : vues KPI 3.1 et 3.2 déjà en base | Moyen : 2 saisons de météo seulement | Comparaison France non faisable | Estimé |
| 1 | Moyen : classe les communes, mais au plus 3 feux par commune sur 10 ans (KPI 1.1), donc des rangs presque ex æquo | Faible : vues KPI 1.1 et 1.2 déjà en base | Élevé : classement peu robuste | Aucune | Hypothèse (la surveillance prioritaire n'est pas chiffrable) |
| 4 | Élevé en théorie | Élevé : trouver et charger une source | Élevé | Source absente, partenaire externe | Hypothèse |

## Étape 3 : classement

| Rang | Objectif | Question | Motif |
|---|---|---|---|
| 1 | 2 | D2 | Impact le plus fort, coût faible, aucune dépendance. Dossier de ROI : `06_roi.md` |
| 2 | 3 | D3 | Complète le rang 1 (quand renforcer), même coût faible |
| 3 | 1 | D1 | Faisable mais classement fragile (écarts de 1 feu) |
| Reporté | 4 | A1, A3 | Donnée absente |

## Ce qu'on abandonne ou reporte

| Objectif | Ce qu'on perd | Pourquoi | Ce que ça coûte |
|---|---|---|---|
| 4 (reporté) | Évaluer la couverture des moyens et proposer trois mesures de renforcement | Pas de source de points d'appui ; le proxy du carroyage DFCI ne discrimine rien (0 % de feux éloignés à 5, 10 et 15 km) | La recommandation dit où et quand surveiller, pas avec quels moyens. Journal : décision 008 |
| 3 (périmètre réduit) | Comparaison avec la France | Seule l'Occitanie est chargée | Pas de lecture nationale. Journal : décision 010 |
| 1 (rang 3) | Priorité de travail, pas abandon | Classement fragile | Zones prioritaires présentées avec la réserve « écarts non significatifs ». Journal : décision 009 |

## Réserves

- Les bénéfices monétaires des objectifs 1 et 4 ne sont que des hypothèses : ils sont classés avec cette réserve.
- L'impact de l'objectif 2 en Haute-Garonne repose sur peu de feux (4 feux en 240 jours-départements de saison sur la fenêtre commune) : la relation est solide en Occitanie, fragile en Haute-Garonne seule.
