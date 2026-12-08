# Dossier de ROI : objectif 2 (rang 1)

Classement : `05_classement_objectifs.md`. Indicateurs : KPI 2.1 et 2.2 dans `02_fiches_indicateurs.md`.
Le projet n'est pas déployé : ce ROI est **prévisionnel**. Il dit ce qui doit être vrai pour que la recommandation vaille son coût, il ne démontre rien.

Statuts : **S** sourcé, **E** estimé (calcul à partir d'un chiffre sourcé et d'une règle écrite), **H** hypothèse.

## 1. Recommandation évaluée

Pour la Haute-Garonne, ne déclencher le **dispositif renforcé** qu'à partir du **niveau 3** de la Météo des forêts, et garder au niveau 2 une surveillance légère.
Situation de référence (baseline, **H**) : le dispositif renforcé est déclenché dès le niveau 2. Le seuil réel actuel du SDIS 31 n'est pas publié (décision 002).

**Horizon** : 3 ans.

## 2. Chiffres de base (couche gold, Haute-Garonne, 2024-06-03 à 2025-12-31, 2 saisons)

| Chiffre | Valeur | Statut | Source |
|---|---|---|---|
| Jours-départements observés | 240 | S | `gold.jour_departement` |
| Jours au niveau 2 ou plus | 67, soit 33,5 par an | S puis E (÷ 2 saisons) | idem |
| Jours au niveau 3 ou plus | 11, soit 5,5 par an | S puis E | idem |
| **Jours évités par an** (passer du seuil 2 au seuil 3) | **28** | E (33,5 − 5,5) | idem |
| Feux au niveau 2 en Haute-Garonne | 3 feux sur 56 jours, soit 0,054 par jour | S | `gold.jour_departement` (KPI 2.1 restreint au 31) |
| Feux manqués par an si le dispositif est levé au niveau 2 | 1,5 | E (28 × 0,054) | idem |
| Feux par jour, Occitanie : niveau 1, 2, 3, 4 | 0,04, 0,35, 0,80, 1,00 | S | `gold.kpi_2_1_taux_feux_par_niveau` |

Limite : 3 feux seulement en Haute-Garonne, donc 0,054 est très incertain. En Occitanie le taux au niveau 2 est de 0,35.

## 3. Coûts

Seul compte ce que la recommandation ajoute par rapport à la baseline. Le jeu de données et la pipeline existent déjà : ils ne sont pas comptés.

| Famille | Poste | Montant | Statut |
|---|---|---|---|
| Initial | Adapter les règles et le tableau de bord (environ 30 jours-personne à 400 € par jour) | 12 000 € | H |
| Récurrent (par an) | Mesure de l'indicateur : relire les KPI 2.1 et 2.2 chaque saison (environ 5 jours à 400 €) | 2 000 € | H |
| Caché (par an) | Coût attendu des feux manqués au niveau 2 : 1,5 feu × coût d'un feu détecté tardivement (20 000 €) | 30 000 € | H (le nombre de feux est E, le coût unitaire est H) |

Coût total sur 3 ans (central) = 12 000 + (2 000 + 30 000) × 3 = **108 000 €**.

## 4. Bénéfices

| Famille | Bénéfice | Indicateur qui le mesure | Montant annuel (central) | Statut |
|---|---|---|---|---|
| Direct | Moyens non mobilisés : 28 jours évités × coût d'un jour de dispositif (12 agents × 8 h × 35 € = 3 360 €) | KPI 2.2 (part des jours au-dessus du seuil) | 94 080 € | Jours : E. Coût d'un jour : H |
| Évité | Heures supplémentaires et usure des équipes | KPI 2.2 | non chiffré | H |
| Non monétaire | Moyens concentrés sur les jours les plus à risque (niveau 3 : 0,80 feu par jour en Occitanie contre 0,35 au niveau 2) | KPI 2.1 | non monétisé | S |

**Plafond du bénéfice** : 28 jours évités par an en Haute-Garonne (couche gold). Aucun bénéfice supérieur à 28 × coût d'un jour n'est défendable. Sur toute l'Occitanie le plafond serait de 1 054 − 254 = 800 jours-départements sur 2 saisons, soit 400 par an (E), mais non retenu : la recommandation vise la Haute-Garonne.

## 5. ROI sur 3 ans (central)

ROI = (bénéfices − coûts) / coûts = (282 240 − 108 000) / 108 000 = **161 %**.

## 6. Échéancier (scénario central, en euros)

| Année | Coût initial | Coût récurrent et caché | Bénéfice | Flux net | Cumul net |
|---|---|---|---|---|---|
| 0 | 12 000 | 0 | 0 | −12 000 | −12 000 |
| 1 | 0 | 32 000 | 94 080 | +62 080 | +50 080 |
| 2 | 0 | 32 000 | 94 080 | +62 080 | +112 160 |
| 3 | 0 | 32 000 | 94 080 | +62 080 | +174 240 |

**Délai de retour** : dès l'année 1 (le cumul devient positif au bout de la première saison). Horizon : 3 ans.

## 7. Trois scénarios

| | Prudent | Central | Optimiste |
|---|---|---|---|
| Coût initial | 12 000 € | 12 000 € | 8 000 € |
| Coût récurrent | 2 000 € | 2 000 € | 1 500 € |
| Coût d'un feu manqué | 40 000 € | 20 000 € | 10 000 € |
| Coût d'un jour de dispositif | 2 000 € | 3 360 € | 4 500 € |
| Bénéfice annuel | 56 000 € | 94 080 € | 126 000 € |
| Coût total sur 3 ans | 198 000 € | 108 000 € | 57 500 € |
| **ROI sur 3 ans** | **−15 %** | **161 %** | **557 %** |
| Délai de retour | jamais (flux net −6 000 € par an) | année 1 | année 1 |

Tous les paramètres de ce tableau sont des hypothèses (H) ; seul le nombre de jours évités est estimé (E).

## 8. Sensibilité (un paramètre à la fois, autres valeurs au central)

| Paramètre | Valeur | ROI sur 3 ans |
|---|---|---|
| Coût d'un jour de dispositif | 1 500 € | 17 % |
| | 2 000 € | 56 % |
| | 4 500 € | 250 % |
| Coût d'un feu manqué | 10 000 € | 348 % |
| | 40 000 € | 43 % |
| | 60 000 € | −2 % |
| Feux manqués par an | 3 | 43 % |
| | 4,5 | −2 % |

**Hypothèse critique** : le **coût d'un feu manqué** (ou, de façon équivalente, le nombre de feux manqués). Le ROI bascule à environ 59 000 € par feu (ou 4,5 feux manqués par an), alors que le coût d'un jour de dispositif peut descendre jusqu'à environ 1 290 € sans faire basculer la décision. C'est aussi le chiffre le moins sourcé : il repose sur 3 feux observés.

## 9. Phrase de synthèse

**À trois ans, ne déclencher le dispositif renforcé qu'à partir du niveau 3 est rentable si un feu manqué au niveau 2 coûte moins d'environ 59 000 € et si les 28 jours évités par an sont confirmés sur plus de deux saisons.**

## 10. Ce que ce ROI ne dit pas

- Le ratio ne dit pas le risque : une seule saison très sèche au niveau 2 suffit à annuler le gain.
- Les vies et la surface sauvegardées ne sont pas monétisées (bénéfice non monétaire).
- Le bénéfice évité se démontre mal : sans groupe de comparaison (départements voisins à risque comparable), il reste une hypothèse.

## 11. Ce qu'il faudrait observer pour confirmer

- Le coût réel d'un jour de dispositif et le seuil actuel du SDIS 31 (demande à lui adresser, décision 002).
- Davantage de saisons de Météo des forêts, pour stabiliser le taux de feux au niveau 2 en Haute-Garonne.
- Le coût moyen d'une intervention et d'un hectare brûlé (sources publiques à trouver).
