# Fiches d'indicateurs

Objectifs de référence : `docs/analyse/objectifs.md`. Chaque fiche suit le modèle du cours : 9 champs, test d'un paramètre, RACER, garde-fous, risque résiduel.

## Sommaire

| KPI | Objectif | Rôle | Intitulé |
|---|---|---|---|
| 1.1 | 1 | Principal | Nombre moyen annuel de départs de feu par commune |
| 1.2 | 1 | Secondaire | Part de la surface forestière par commune |
| 2.1 | 2 | Principal | Taux de départs de feu par niveau de danger |
| 2.2 | 2 | Secondaire | Part des journées nécessitant une surveillance renforcée |
| 3.1 | 3 | Principal | Indice de saisonnalité des départs de feu |
| 3.2 | 3 | Secondaire | Jours d'indice supérieur ou égal à N par mois |
| 4.1 | 4 | Principal (proxy) | Part des départs de feu éloignés d'un point d'appui |

## Consigne

1. Écrire la formule de l'indicateur : numérateur, dénominateur, paramètres.
2. Choisir un paramètre, changer sa valeur : dire ce qui change dans la fiche, décision comprise, et ce qui ne change pas.
3. Ouvrir les données : écrire la source exacte et la ligne de faisabilité. Si un terme de la formule n'a pas de champ, écrire le proxy, son biais et le sens du biais (surestimation ou sous-estimation).

---

# Objectif 1 — Cartographier les zones les plus exposées aux incendies

## KPI 1.1 (principal) — Nombre moyen annuel de départs de feu par commune

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Quelles sont les 10 communes de Haute-Garonne qui enregistrent le plus de départs de feu ? Objectif 1. |
| 2. Formule | Numérateur : nombre total de départs de feu dans la commune. Dénominateur : nombre d'années étudiées. KPI = nombre de départs de feu / nombre d'années. Unité : feux par commune et par an. |
| 3. Paramètres | Période : 5 ou 10 ans ; territoire : Haute-Garonne (31) ; nombre de communes : Top 10. |
| 4. Périmètre, période, granularité, fréquence | Haute-Garonne ; période proposée : 2016–2025 ; commune ; recalcul annuel. |
| 5. Source et champs | BDIFF : date, commune, département. IGN Admin Express : limites communales. IGN BD Forêt V2 : couverture forestière. Fiches : `docs/sources/fiche-BDIFF.md`, `docs/sources/fiche-BD-Foret-V2.md`. |
| 6. Lignes utilisables | Non vérifiées : export BDIFF non ouvert. À mesurer : part des lignes avec date, commune et département renseignés. |
| 7. Proxy et biais | Si les coordonnées exactes manquent, utiliser la commune déclarée. Biais : considérer toute la commune comme exposée surestime la surface réellement concernée. |
| 8. Décision éclairée | Classer les communes et proposer une surveillance prioritaire dans les 10 premières, en tenant compte de leur couverture forestière. |
| 9. Propriétaire | À définir avec l'équipe. |

**Test d'un paramètre :** passer de 10 à 15 communes.

- Ce qui change : la carte affiche 15 communes au lieu de 10 ; la surveillance pourrait être répartie sur davantage de territoires.
- Ce qui ne change pas : la formule, les sources, la période et la méthode de calcul.
- Décision : élargir la liste des communes prioritaires si les ressources le permettent.

**RACER :**

- Relevant : permet d'identifier les communes prioritaires.
- Accepted : à confirmer avec le SDIS 31.
- Credible : oui si les données historiques sont complètes.
- Easy : simple comptage des départs de feu par commune.
- Robust : dépend de la période et de la qualité des localisations.

**Garde-fous :**

- Afficher le nombre total de feux avec la moyenne annuelle.
- Fixer la période avant de calculer le classement.
- Ne pas considérer toute la commune comme présentant le même risque.
- Vérifier les communes ayant peu de données.

**Risque résiduel :** les feux non déclarés ne sont pas comptabilisés et le passé ne garantit pas le risque futur.

---

## KPI 1.2 (secondaire) — Part de la surface forestière par commune

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Quelle proportion de chaque commune est couverte par la forêt ? Complément de l'objectif 1. |
| 2. Formule | Numérateur : surface forestière de la commune. Dénominateur : surface totale de la commune. KPI = (surface forestière / surface totale) × 100. Unité : %. |
| 3. Paramètres | Territoire : Haute-Garonne ; type de végétation ; millésime BD Forêt V2. |
| 4. Périmètre, période, granularité, fréquence | Haute-Garonne ; commune ; mise à jour selon les données IGN. |
| 5. Source et champs | IGN BD Forêt V2 : polygones forestiers et géométrie. IGN Admin Express : limites communales. Fiche : `docs/sources/fiche-BD-Foret-V2.md`. |
| 6. Lignes utilisables | Non vérifiées : fichiers géographiques à ouvrir. |
| 7. Proxy et biais | Les polygones forestiers IGN estiment la couverture forestière. Biais : un millésime ancien (2007–2018) peut surestimer ou sous-estimer la surface forestière actuelle. |
| 8. Décision éclairée | Compléter le classement des communes avec leur couverture forestière. |
| 9. Propriétaire | À définir avec l'équipe. |

**Test d'un paramètre :** modifier les types de végétation inclus.

- Ce qui change : la surface forestière calculée et la comparaison entre communes.
- Ce qui ne change pas : les départs de feu historiques et les limites administratives.
- Décision : réexaminer les priorités si l'exposition forestière estimée change.

**RACER :**

- Relevant : complète l'analyse territoriale.
- Accepted : à confirmer avec le SDIS 31.
- Credible : dépend du millésime IGN.
- Easy : nécessite une jointure spatiale.
- Robust : sensible à la définition de la forêt.

**Garde-fous :**

- Afficher le millésime des données.
- Ne pas confondre couverture forestière et probabilité d'incendie.
- Vérifier les différences entre les dates des données géographiques.

**Risque résiduel :** la couverture forestière ne dit rien sur la cause ni sur la fréquence des départs de feu.

---

# Objectif 2 — Mesurer la relation entre la Météo des forêts et les départs de feu

## KPI 2.1 (principal) — Taux de départs de feu par niveau de danger

| Champ | Valeur |
|---|---|
| 1. Question et objectif | À partir de quel niveau de danger de la Météo des forêts observe-t-on une hausse nette des départs de feu en Occitanie ? Objectif 2. |
| 2. Formule | Numérateur : nombre de départs de feu enregistrés au niveau de danger étudié. Dénominateur : nombre de journées-départements de ce niveau. KPI = nombre de départs de feu / nombre de journées-départements du niveau. Unité : feux par journée-département. |
| 3. Paramètres | Niveaux : 1 à 4 de `niveau_j1` ; période : au moins 3 années communes ; territoire : Occitanie. |
| 4. Périmètre, période, granularité, fréquence | Occitanie ; période proposée : 2024–2026 sous réserve de disponibilité ; département et jour ; recalcul après chaque saison. |
| 5. Source et champs | BDIFF : date, commune, département. Archives de la Météo des forêts : date, département, niveau de danger. Fiches : `docs/sources/fiche-BDIFF.md`, `docs/sources/fiche-Archives-meteo-des-forets.md`. |
| 6. Lignes utilisables | Non vérifiées : exports à ouvrir. À mesurer : part des enregistrements avec date, département et niveau de danger permettant le croisement. |
| 7. Proxy et biais | Le danger départemental remplace le danger local exact. Biais : le danger réel à l'endroit de l'incendie peut être surestimé ou sous-estimé selon les conditions locales. |
| 8. Décision éclairée | Identifier le premier niveau de danger associé à une hausse nette des départs de feu et proposer un seuil de surveillance renforcée. |
| 9. Propriétaire | À définir avec l'équipe. |

**Test d'un paramètre :** passer le seuil de déclenchement de « élevé » à « modéré ».

- Ce qui change : davantage de journées peuvent nécessiter une surveillance renforcée, ce qui augmente potentiellement les coûts.
- Ce qui ne change pas : la formule, les données historiques et les taux calculés pour chaque niveau.
- Décision : comparer les deux seuils avant de choisir celui qui correspond aux risques et aux moyens disponibles.

**RACER :**

- Relevant : directement lié au déclenchement de la surveillance.
- Accepted : à confirmer avec le SDIS 31.
- Credible : oui si les données météorologiques et les incendies sont correctement croisés.
- Easy : nécessite un regroupement par date, département et niveau.
- Robust : sensible à la qualité des données et aux années étudiées.

**Garde-fous :**

- Afficher le nombre de feux et le nombre de journées-départements par niveau.
- Ne pas comparer uniquement les nombres bruts de feux.
- Fixer la période avant l'analyse.
- Vérifier les niveaux représentés par peu de journées.

**Risque résiduel :** la météo n'explique pas toutes les causes des départs de feu ; 2 à 3 saisons ne prouvent pas une causalité.

---

## KPI 2.2 (secondaire) — Part des journées nécessitant une surveillance renforcée

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Combien de journées nécessiteraient une surveillance renforcée selon le seuil choisi ? Complément de l'objectif 2. |
| 2. Formule | Numérateur : nombre de journées-départements dont le danger est supérieur ou égal au seuil. Dénominateur : nombre total de journées-départements observées. KPI = (journées-départements au-dessus du seuil / journées-départements observées) × 100. Unité : %. |
| 3. Paramètres | Seuil : niveau 2, 3 ou 4 ; période ; départements d'Occitanie. |
| 4. Périmètre, période, granularité, fréquence | Occitanie ; saison de la Météo des forêts ; département et jour ; calcul mensuel et annuel. |
| 5. Source et champs | Archives de la Météo des forêts : date, département, niveau de danger. Fiche : `docs/sources/fiche-Archives-meteo-des-forets.md`. |
| 6. Lignes utilisables | Non vérifiées pour l'Occitanie : fichiers 2024 et 2026 ouverts (96 départements), fichier 2025 non ouvert. |
| 7. Proxy et biais | Les journées au-dessus du seuil estiment la charge de surveillance. Biais : surestime la mobilisation réelle si plusieurs zones sont couvertes par les mêmes équipes. |
| 8. Décision éclairée | Estimer la charge de surveillance et vérifier sa compatibilité avec les moyens du SDIS 31. |
| 9. Propriétaire | À définir avec l'équipe. |

**Test d'un paramètre :** passer le seuil de « élevé » à « modéré ».

- Ce qui change : la part de journées nécessitant une surveillance augmente ou reste identique.
- Ce qui ne change pas : les archives, les dates et les départements étudiés.
- Décision : réévaluer les effectifs et les coûts avant de retenir le seuil.

**RACER :**

- Relevant : mesure la charge potentielle de surveillance.
- Accepted : à confirmer avec le SDIS 31.
- Credible : dépend de la complétude des archives.
- Easy : simple comptage par niveau de danger.
- Robust : dépend du seuil choisi.

**Garde-fous :**

- Afficher le nombre absolu de journées-départements avec le pourcentage.
- Distinguer les journées-départements des journées calendaires.
- Ne pas confondre journée au-dessus du seuil et intervention réelle.
- Vérifier les moyens humains et financiers disponibles.

**Risque résiduel :** un jour au-dessus du seuil sans feu n'est pas forcément une fausse alerte : le dispositif a pu fonctionner.

---

# Objectif 3 — Évolution spatio-temporelle du risque (Haute-Garonne, Occitanie, France)

## KPI 3.1 (principal) — Indice de saisonnalité des départs de feu

| Champ | Valeur |
|---|---|
| 1. Question et objectif | En quels mois renforcer les effectifs, et la Haute-Garonne diffère-t-elle de l'Occitanie et de la France ? Objectif 3. |
| 2. Formule | Numérateur : nombre de départs de feu du mois m. Dénominateur : nombre de départs de feu de l'année. Unité : % de l'année. |
| 3. Paramètres | Période (3 ou 5 ans ; 2020–2025 proposé) ; mois ou trimestre ; territoire (31, Occitanie, France). |
| 4. Périmètre, période, granularité, fréquence | Haute-Garonne, Occitanie, France métropolitaine ; mois ; recalcul annuel après validation de la campagne BDIFF. |
| 5. Source et champs | BDIFF (export CSV, `bdiff.agriculture.gouv.fr/incendies`) : `Alerte` (date), `Département`. Fiche : `docs/sources/fiche-BDIFF.md`. |
| 6. Lignes utilisables | Non vérifiées : export CSV non ouvert. À mesurer : part des lignes avec `Alerte` et `Département` renseignés. |
| 7. Proxy et biais | Un feu est rattaché au mois de son alerte, même s'il dure plusieurs jours (date d'alerte, pas de début réel) : biais faible sur le mois. Exhaustivité moindre avant 2020 hors aire méditerranéenne : sous-estimation des feux en Haute-Garonne. |
| 8. Décision éclairée | Valeur élevée sur un mois : y concentrer les effectifs. Répartition étalée : vigilance régulière. |
| 9. Propriétaire | À définir avec l'équipe. |

**Test d'un paramètre :** passer de 3 à 5 ans.

- Ce qui change : la valeur, qui est lissée des années atypiques.
- Ce qui ne change pas : la définition du feu et la source.
- Décision : ne change que si le mois de pic change.

**RACER :**

- Relevant : lié aux effectifs par période.
- Accepted : à confirmer avec le SDIS 31 (définition de « départ de feu »).
- Credible : oui si la période et la date de référence sont fixées.
- Easy : simple comptage par mois.
- Robust : fragile avec peu de feux.

**Garde-fous :**

- Volume : nombre de feux affiché à côté de la part.
- Seuil plancher : en dessous de N feux par an (à fixer avant les résultats), la part n'est pas lue.
- Règle fixée à l'avance : période et date de référence écrites avant les résultats.
- Détournement possible : choisir la période d'une seule saison favorable pour faire apparaître un pic ; le volume et la période fixe le rendent visible.

**Risque résiduel :** le volume ne voit pas les feux non déclarés ; classer un territoire peut le stigmatiser.

---

## KPI 3.2 (secondaire) — Jours d'indice supérieur ou égal à N par mois

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Le danger météo explique-t-il le pic de saisonnalité ? Prépare le KPI 3.1. Objectif 3. |
| 2. Formule | Numérateur : nombre de jours où `niveau_j1` ≥ N dans le mois. Dénominateur : nombre de jours de saison dans le mois. Unité : %. |
| 3. Paramètres | N = 2, 3 ou 4 ; territoire. |
| 4. Périmètre, période, granularité, fréquence | 31, Occitanie (13 départements), France ; juin à octobre, 2024–2026 ; mensuel. |
| 5. Source et champs | Archives de la Météo des forêts (data.gouv.fr, Météo-France) : `date`, `num_dep`, `niveau_j1`. Fiche : `docs/sources/fiche-Archives-meteo-des-forets.md`. |
| 6. Lignes utilisables | Fichiers 2024 et 2026 vérifiés : 11 520 et 12 576 lignes, 96 départements. Fichier 2025 non ouvert. Part de `niveau_j1` renseigné : à mesurer. |
| 7. Proxy et biais | `niveau_j1` est une prévision à J+1, pas le danger observé : surestimation ou sous-estimation possible du danger réel. Hors saison, pas de donnée : les mois de novembre à mai ne se comparent pas. |
| 8. Décision éclairée | Si le nombre de jours doublait, le SDIS 31 mobiliserait le dispositif plus souvent : relever N si la charge dépasse le budget (à demander). |
| 9. Propriétaire | À définir avec l'équipe. |

**Test d'un paramètre :** passer N de 3 à 2.

- Ce qui change : le nombre de jours comptés augmente, donc la charge estimée.
- Ce qui ne change pas : les archives, les départements et les dates.
- Décision : choisir N selon le budget de mobilisation.

**RACER :**

- Relevant : explique le pic de saisonnalité.
- Accepted : à confirmer avec le SDIS 31.
- Credible : oui si N est fixé avant les résultats.
- Easy : simple comptage.
- Robust : dépend de N et de 2 à 3 saisons.

**Garde-fous :**

- Afficher le nombre de jours en valeur absolue.
- Fixer N avant de voir les résultats.
- Part des jours au-dessus de N sans feu, comme contrepoids.

**Risque résiduel :** un jour sans feu n'est pas forcément une fausse alerte.

**Rôle dans le jeu :** KPI secondaire (explique 3.1). Contexte, non piloté : la saison.

---

# Objectif 4 — Moyens de prévention et de surveillance

## KPI 4.1 (principal, proxy) — Part des départs de feu éloignés d'un point d'appui

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Quels secteurs prioritaires de Haute-Garonne sont mal couverts ? Objectif 4. |
| 2. Formule | Numérateur : départs de feu à plus de X km du point d'appui le plus proche. Dénominateur : départs de feu de Haute-Garonne sur la période. Unité : %. |
| 3. Paramètres | X = 5, 10 ou 15 km ; type de point d'appui (poste de secours, point de rencontre, caméra) ; période. |
| 4. Périmètre, période, granularité, fréquence | Haute-Garonne ; 2020–2025 proposé ; commune ; annuel. |
| 5. Source et champs | BDIFF : `Commune`, `Alerte`. Admin Express : centroïdes des communes. Points d'appui : **source non retenue à ce jour** (points de rencontre des secours, carroyage DFCI ou BD TOPO du défi) : fiche et décision au journal à créer. |
| 6. Lignes utilisables | Non vérifiable : la source des points d'appui n'est pas dans l'inventaire et l'export BDIFF n'est pas ouvert. |
| 7. Proxy et biais | Terme sans champ : « couverture réelle en moyens de surveillance ». Proxy : distance à un point d'appui connu. Biais : une distance courte ne prouve pas une couverture effective (personnel, délai) ; **surestimation de la couverture**. Distance à vol d'oiseau depuis le centroïde de la commune, non depuis le lieu du feu : imprécision. |
| 8. Décision éclairée | Part élevée : installer ou déplacer des moyens vers ces secteurs. Part faible : maintenir le dispositif. |
| 9. Propriétaire | À définir avec l'équipe. |

**Test d'un paramètre :** passer X de 10 à 5 km.

- Ce qui change : la part de feux « éloignés » augmente et la liste des secteurs prioritaires s'allonge.
- Ce qui ne change pas : la source des feux et la définition d'un feu.
- Décision : choisir X selon les moyens déployables.

**RACER :**

- Relevant : indirect (proxy).
- Accepted : à valider avec le SDIS 31.
- Credible : seulement si X et le type de point d'appui sont fixés.
- Easy : dépend de la source à ajouter.
- Robust : fragile (X modifiable).

**Garde-fous :**

- Contrepoids : part du territoire situé à plus de X km d'un point d'appui. Élargir X améliore le chiffre sans changer la réalité ; le contrepoids montre le zonage.
- Volume : nombre de feux par secteur, avec seuil plancher avant de classer un secteur.
- Règle fixée à l'avance : X choisi avant les résultats.

**Risque résiduel :** la proximité ne mesure ni la rapidité d'intervention ni la compétence, et un secteur sans feu n'est pas forcément bien couvert.

---

# Jeu d'indicateurs v0

| Rôle | Indicateur |
|---|---|
| KPI principal (obj. 1) | 1.1 Nombre moyen annuel de départs de feu par commune |
| KPI secondaire (obj. 1) | 1.2 Part de la surface forestière par commune |
| KPI principal (obj. 2) | 2.1 Taux de départs de feu par niveau de danger |
| KPI secondaire (obj. 2) | 2.2 Part des journées nécessitant une surveillance renforcée |
| KPI principal (obj. 3) | 3.1 Indice de saisonnalité |
| KPI secondaire (obj. 3) | 3.2 Jours d'indice ≥ N par mois |
| KPI principal (obj. 4) | 4.1 Part des feux éloignés d'un point d'appui (proxy) |
| Garde-fous | Volume de feux ; nombre de journées-départements ; part du territoire éloigné |
| Contexte | La saison |
| Écarté | Corrélation feux / température : l'indice la contient déjà ; aucune décision ne change |

**Pré-mortem (à compléter en groupe) :** raisons plausibles d'échec : (1) BDIFF incomplète en Haute-Garonne, (2) source des points d'appui absente ou imprécise, (3) 2 à 3 saisons de météo, trop court.








+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++


# Objectifs SMART et fiches d'indicateurs — SDIS Occitanie

## Sommaire

| KPI | Objectif | Rôle | Intitulé |
|---|---|---|---|
| 1.1 | 1 | Principal | Taux de concentration des départs de feu dans les communes prioritaires |
| 1.2 | 1 | Secondaire | Taux de couverture des surfaces forestières par le ciblage territorial |
| 2.1 | 2 | Principal | Taux de captation des départs de feu par le seuil de surveillance retenu |
| 2.2 | 2 | Secondaire | Taux de mobilisation prévisionnelle du dispositif de surveillance |
| 3.1 | 3 | Principal | Taux de couverture temporelle des départs de feu par les mois prioritaires |
| 3.2 | 3 | Secondaire | Taux de couverture des journées à danger élevé par le calendrier de surveillance |
| 4.1 | 4 | Principal (proxy) | Taux de couverture géographique des départs de feu par les points d'appui |

---

# Objectif 1 — Optimiser le ciblage territorial des actions de prévention et de surveillance

## Objectif SMART

Identifier et cartographier, d'ici le 11 décembre 2026,
les 10 communes prioritaires de Haute-Garonne à partir
des départs de feu enregistrés sur la période 2016–2025,
avec pour cible de couvrir au moins 50 % des départs de feu
historiques et 30 % de la surface forestière départementale,
afin d'orienter les actions de prévention et de surveillance
du SDIS 31.

## Justification SMART

| Critère | Justification |
|---|---|
| Spécifique | Optimiser le ciblage territorial des actions de prévention dans les 10 communes prioritaires de Haute-Garonne. |
| Mesurable | Couvrir au moins 50 % des départs de feu et 30 % de la surface forestière départementale. |
| Atteignable | Exploiter les données BDIFF, IGN BD Forêt V2 et Admin Express, sous réserve de leur disponibilité et de leur qualité. |
| Réaliste | Orienter les moyens de prévention et de surveillance vers les communes prioritaires. |
| Temporel | Période d'analyse : 2016–2025. Échéance : 11 décembre 2026. |

## KPI 1.1 (principal) — Taux de concentration des départs de feu dans les communes prioritaires

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Évaluer la pertinence du ciblage des 10 communes prioritaires en mesurant leur capacité à concentrer les départs de feu historiques. Objectif 1. |
| 2. Formule | Numérateur : nombre de départs de feu dans les communes prioritaires. Dénominateur : nombre total de départs de feu en Haute-Garonne. KPI = (numérateur / dénominateur) × 100. Unité : %. Cible proposée : ≥ 50 %. Sens d'amélioration : maximisation à nombre de communes constant. |
| 3. Paramètres | Nombre de communes : 10. Période : 2016–2025. Cible : 50 %. |
| 4. Périmètre, période, granularité, fréquence | Haute-Garonne (31) ; 2016–2025 ; commune ; recalcul annuel. |
| 5. Source et champs | BDIFF : date d'alerte, commune, département. IGN Admin Express : limites communales. Fiche : `docs/sources/fiche-BDIFF.md`. |
| 6. Lignes utilisables | Non vérifiées. Mesurer la proportion des lignes disposant d'une date, d'une commune et d'un département renseignés. |
| 7. Proxy et biais | La concentration historique des départs de feu est utilisée comme indicateur de pertinence du ciblage futur. Biais : les communes historiquement exposées ne sont pas nécessairement celles qui seront les plus exposées à l'avenir. |
| 8. Décision éclairée | Si le KPI atteint 50 %, maintenir le ciblage sous réserve de validation. Sinon, réexaminer la sélection des communes ou envisager un élargissement selon les moyens disponibles. |
| 9. Propriétaire | Responsable de l'analyse territoriale, à valider avec l'équipe. |

## KPI 1.2 (secondaire) — Taux de couverture des surfaces forestières par le ciblage territorial

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Évaluer la proportion du patrimoine forestier départemental incluse dans les communes prioritaires. Objectif 1. |
| 2. Formule | Numérateur : surface forestière totale des communes prioritaires. Dénominateur : surface forestière totale de Haute-Garonne. KPI = (numérateur / dénominateur) × 100. Unité : %. Cible proposée : ≥ 30 %. Sens d'amélioration : maximisation sous contrainte des moyens disponibles. |
| 3. Paramètres | Nombre de communes : 10. Types de végétation retenus. Millésime BD Forêt V2. Cible : 30 %. |
| 4. Périmètre, période, granularité, fréquence | Haute-Garonne ; millésime IGN disponible ; commune ; recalcul selon l'actualisation des données géographiques. |
| 5. Source et champs | IGN BD Forêt V2 : polygones forestiers, types de végétation et géométrie. IGN Admin Express : limites communales. Fiche : `docs/sources/fiche-BD-Foret-V2.md`. |
| 6. Lignes utilisables | Non vérifiées. Vérifier la validité des géométries et la possibilité de réaliser une intersection spatiale. |
| 7. Proxy et biais | La surface forestière incluse dans les communes prioritaires représente une couverture territoriale potentielle et non une surveillance effective. Un millésime ancien peut surestimer ou sous-estimer la surface forestière actuelle. |
| 8. Décision éclairée | Si le KPI est inférieur à 30 %, réexaminer le ciblage territorial en tenant compte des surfaces forestières exclues et des résultats du KPI 1.1. |
| 9. Propriétaire | Responsable de l'analyse territoriale, à valider avec l'équipe. |

---

# Objectif 2 — Optimiser le seuil de déclenchement de la surveillance météorologique

## Objectif SMART

Déterminer, d'ici le 11 décembre 2026, un seuil de
déclenchement de la surveillance renforcée en Occitanie,
à partir des données historiques de départs de feu et
des niveaux de danger de la Météo des forêts sur la
période 2024–2026, permettant de capter au moins 80 %
des départs de feu tout en limitant la mobilisation
prévisionnelle du dispositif à 40 % des journées-départements
observées, afin d'optimiser l'utilisation des moyens
de surveillance du SDIS.

## Justification SMART

| Critère | Justification |
|---|---|
| Spécifique | Déterminer un seuil météorologique de déclenchement de la surveillance renforcée. |
| Mesurable | Capter au moins 80 % des départs de feu tout en limitant la mobilisation à 40 % des journées-départements observées. |
| Atteignable | Croiser les données BDIFF et les archives de la Météo des forêts, sous réserve de leur complétude. |
| Réaliste | Rechercher un équilibre entre la couverture du risque et la mobilisation des moyens disponibles. |
| Temporel | Période d'analyse : 2024–2026. Échéance : 11 décembre 2026. |

## KPI 2.1 (principal) — Taux de captation des départs de feu par le seuil de surveillance retenu

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Évaluer la capacité du seuil météorologique retenu à identifier les journées-départements associées aux départs de feu. Objectif 2. |
| 2. Formule | Numérateur : nombre de départs de feu associés à un niveau de danger supérieur ou égal à N. Dénominateur : nombre total de départs de feu disposant d'une donnée météorologique exploitable. KPI = (numérateur / dénominateur) × 100. Unité : %. Cible proposée : ≥ 80 %. Sens d'amélioration : maximisation. |
| 3. Paramètres | Seuil N = 2, 3 ou 4. Période : 2024–2026. Cible : 80 %. |
| 4. Périmètre, période, granularité, fréquence | Occitanie ; 2024–2026 ; département et jour ; recalcul après chaque saison. |
| 5. Source et champs | BDIFF : date d'alerte, commune, département. Archives de la Météo des forêts : `date`, `num_dep`, `niveau_j1`. Fiches : `docs/sources/fiche-BDIFF.md`, `docs/sources/fiche-Archives-meteo-des-forets.md`. |
| 6. Lignes utilisables | Non vérifiées. Mesurer la proportion des départs de feu pouvant être associés à un niveau de danger selon leur date et leur département. |
| 7. Proxy et biais | Le danger météorologique départemental remplace le danger local au lieu du départ de feu. Le niveau `niveau_j1` correspond à une prévision à J+1. Le danger réel peut être surestimé ou sous-estimé. |
| 8. Décision éclairée | Si le KPI est inférieur à 80 %, envisager un abaissement du seuil N, sous réserve de respecter la contrainte de mobilisation définie par le KPI 2.2. |
| 9. Propriétaire | Responsable de l'analyse météorologique, à valider avec l'équipe. |

## KPI 2.2 (secondaire) — Taux de mobilisation prévisionnelle du dispositif de surveillance

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Évaluer la charge potentielle de surveillance générée par le seuil météorologique retenu. Objectif 2. |
| 2. Formule | Numérateur : nombre de journées-départements dont le niveau de danger est supérieur ou égal à N. Dénominateur : nombre total de journées-départements observées avec un niveau de danger renseigné. KPI = (numérateur / dénominateur) × 100. Unité : %. Cible proposée : ≤ 40 %. Sens d'amélioration : minimisation sous réserve d'atteindre la cible du KPI 2.1. |
| 3. Paramètres | Seuil N = 2, 3 ou 4. Période : 2024–2026. Cible maximale : 40 %. |
| 4. Périmètre, période, granularité, fréquence | Occitanie ; saisons de la Météo des forêts 2024–2026 ; département et jour ; recalcul mensuel et saisonnier. |
| 5. Source et champs | Archives de la Météo des forêts : `date`, `num_dep`, `niveau_j1`. Fiche : `docs/sources/fiche-Archives-meteo-des-forets.md`. |
| 6. Lignes utilisables | Fichiers 2024 et 2026 ouverts. Fichier 2025 non vérifié. Mesurer la proportion des journées-départements d'Occitanie disposant d'un niveau de danger exploitable. |
| 7. Proxy et biais | Le nombre de journées-départements dépassant le seuil représente une estimation de la charge de surveillance et non une mobilisation réelle des effectifs. La charge peut être surestimée si plusieurs territoires sont couverts par les mêmes équipes. |
| 8. Décision éclairée | Si le KPI dépasse 40 %, envisager un relèvement du seuil ou une adaptation des moyens, sans compromettre la cible du KPI 2.1. Si aucun seuil ne satisfait les deux cibles, présenter les compromis possibles. |
| 9. Propriétaire | Responsable de l'analyse météorologique, à valider avec l'équipe. |

---

# Objectif 3 — Optimiser la planification saisonnière des moyens de surveillance

## Objectif SMART

Élaborer, d'ici le 11 décembre 2026, un calendrier
saisonnier de surveillance renforcée pour le SDIS 31,
en identifiant les mois prioritaires à partir des départs
de feu enregistrés entre 2020 et 2025 et des niveaux
de danger météorologique observés dans les archives
de juin à octobre sur la période 2024–2026.

Ce calendrier devra viser une couverture d'au moins
80 % des départs de feu historiques et 90 % des
journées-départements à danger élevé, dans la limite
d'une durée de mobilisation fixée à l'avance, en comparant
la Haute-Garonne à l'Occitanie et à la France métropolitaine.

## Justification SMART

| Critère | Justification |
|---|---|
| Spécifique | Élaborer un calendrier saisonnier de mobilisation des moyens du SDIS 31. |
| Mesurable | Couvrir au moins 80 % des départs de feu et 90 % des journées-départements à danger élevé. |
| Atteignable | Exploiter les données historiques BDIFF et les archives de Météo-France, sous réserve de leur complétude. |
| Réaliste | Concentrer les moyens de surveillance sur les périodes prioritaires, dans la limite des ressources disponibles. |
| Temporel | Départs de feu : 2020–2025. Données météorologiques : juin à octobre 2024–2026. Échéance : 11 décembre 2026. |

## KPI 3.1 (principal) — Taux de couverture temporelle des départs de feu par les mois prioritaires

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Évaluer la pertinence du calendrier saisonnier de mobilisation en mesurant la proportion des départs de feu couverte par les mois prioritaires. Objectif 3. |
| 2. Formule | Numérateur : nombre de départs de feu enregistrés pendant les mois prioritaires. Dénominateur : nombre total de départs de feu enregistrés sur la période étudiée. KPI = (numérateur / dénominateur) × 100. Unité : %. Cible proposée : ≥ 80 %. Sens d'amélioration : maximisation à durée de mobilisation constante. |
| 3. Paramètres | Nombre maximal de mois prioritaires : à valider. Période : 2020–2025. Cible : 80 %. |
| 4. Périmètre, période, granularité, fréquence | Haute-Garonne, Occitanie et France métropolitaine ; 2020–2025 ; mois et territoire ; recalcul annuel. |
| 5. Source et champs | BDIFF : `Alerte`, `Département`, commune. Fiche : `docs/sources/fiche-BDIFF.md`. |
| 6. Lignes utilisables | Non vérifiées. Mesurer la proportion des lignes disposant d'une date d'alerte et d'un département renseignés. |
| 7. Proxy et biais | La date d'alerte est utilisée comme approximation de la date réelle du départ de feu. Les tendances historiques ne garantissent pas la répartition future des incendies. |
| 8. Décision éclairée | Si le KPI est inférieur à 80 %, réexaminer les mois prioritaires ou proposer une extension de la période de surveillance selon les moyens disponibles. |
| 9. Propriétaire | Responsable de l'analyse temporelle, à valider avec l'équipe. |

## KPI 3.2 (secondaire) — Taux de couverture des journées à danger élevé par le calendrier de surveillance

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Évaluer l'adéquation du calendrier saisonnier avec les périodes de danger météorologique élevé. Objectif 3. |
| 2. Formule | Numérateur : nombre de journées-départements de danger supérieur ou égal à N incluses dans les mois prioritaires. Dénominateur : nombre total de journées-départements de danger supérieur ou égal à N sur les saisons étudiées. KPI = (numérateur / dénominateur) × 100. Unité : %. Cible proposée : ≥ 90 %. Sens d'amélioration : maximisation à durée de surveillance constante. |
| 3. Paramètres | Seuil N = 3, à valider. Nombre maximal de mois prioritaires : à valider. Cible : 90 %. |
| 4. Périmètre, période, granularité, fréquence | Haute-Garonne, Occitanie et France métropolitaine ; juin à octobre 2024–2026 ; département et jour, agrégation mensuelle ; recalcul saisonnier. |
| 5. Source et champs | Archives de la Météo des forêts : `date`, `num_dep`, `niveau_j1`. Fiche : `docs/sources/fiche-Archives-meteo-des-forets.md`. |
| 6. Lignes utilisables | Fichier 2024 : 11 520 lignes. Fichier 2026 : 12 576 lignes. Fichier 2025 non vérifié. Mesurer la proportion des niveaux de danger renseignés et exploitables. |
| 7. Proxy et biais | Le niveau `niveau_j1` est une prévision à J+1 et non une mesure du danger réellement observé. Les mois hors saison ne sont pas couverts par les archives utilisées. Le danger réel peut être surestimé ou sous-estimé. |
| 8. Décision éclairée | Si le KPI est inférieur à 90 %, modifier les mois prioritaires ou envisager une extension de la surveillance, en tenant compte du KPI 3.1 et des moyens disponibles. |
| 9. Propriétaire | Responsable de l'analyse temporelle, à valider avec l'équipe. |

---

# Objectif 4 — Optimiser la couverture géographique des moyens de prévention et de surveillance

## Objectif SMART

Évaluer et cartographier, d'ici le 11 décembre 2026,
la couverture géographique potentielle des points d'appui
en Haute-Garonne, à partir des départs de feu enregistrés
entre 2020 et 2025, avec pour cible de couvrir au moins
90 % des départs de feu historiques dans un rayon de
10 km autour des points d'appui, afin d'identifier les
secteurs nécessitant un renforcement ou un redéploiement
des moyens de prévention et de surveillance.

La réalisation de cet objectif est conditionnée par
l'obtention d'une source géographique fiable des points d'appui.

## Justification SMART

| Critère | Justification |
|---|---|
| Spécifique | Évaluer la couverture géographique potentielle des points d'appui en Haute-Garonne. |
| Mesurable | Viser une couverture d'au moins 90 % des départs de feu historiques dans un rayon de 10 km. |
| Atteignable | Conditionné par la disponibilité d'une source géographique fiable des points d'appui et des données de localisation des départs de feu. |
| Réaliste | Orienter le renforcement ou le redéploiement territorial des moyens du SDIS 31. |
| Temporel | Période d'analyse : 2020–2025. Échéance : 11 décembre 2026. |

## KPI 4.1 (principal, proxy) — Taux de couverture géographique des départs de feu par les points d'appui

| Champ | Valeur |
|---|---|
| 1. Question et objectif | Évaluer la capacité du réseau de points d'appui à couvrir géographiquement les zones associées aux départs de feu historiques. Objectif 4. |
| 2. Formule | Numérateur : nombre de départs de feu situés à une distance inférieure ou égale à X km du point d'appui le plus proche. Dénominateur : nombre total de départs de feu disposant d'une localisation exploitable. KPI = (numérateur / dénominateur) × 100. Unité : %. Cible proposée : ≥ 90 %. Sens d'amélioration : maximisation à distance X constante. |
| 3. Paramètres | Distance X = 10 km, à valider. Type de point d'appui : à définir. Période : 2020–2025. Cible : 90 %. |
| 4. Périmètre, période, granularité, fréquence | Haute-Garonne ; 2020–2025 ; départ de feu ou commune selon la précision disponible ; recalcul annuel. |
| 5. Source et champs | BDIFF : `Commune`, `Alerte`, coordonnées si disponibles. IGN Admin Express : géométrie et centroïdes des communes. Source géographique des points d'appui : non retenue à ce jour. |
| 6. Lignes utilisables | Non vérifiables actuellement. La source des points d'appui doit être identifiée et la proportion des départs de feu localisables doit être mesurée. |
| 7. Proxy et biais | La distance à vol d'oiseau représente une approximation de la couverture opérationnelle. En l'absence de coordonnées exactes, le centroïde communal est utilisé. La proximité géographique peut surestimer la couverture réelle, car elle ne prend pas en compte les délais, l'accessibilité, les effectifs et la disponibilité des moyens. |
| 8. Décision éclairée | Si le KPI est inférieur à 90 %, identifier les secteurs éloignés des points d'appui et proposer des scénarios de renforcement ou de redéploiement. Si la cible est atteinte, maintenir le dispositif sous réserve d'une validation opérationnelle. |
| 9. Propriétaire | Responsable de l'analyse de la couverture territoriale, à valider avec l'équipe. |

---

# Synthèse des objectifs et des KPI

| Objectif | KPI | Rôle | Cible proposée | Sens d'amélioration |
|---|---|---|---|---|
| O1 | 1.1 — Taux de concentration des départs de feu dans les communes prioritaires | Principal | ≥ 50 % | Maximisation |
| O1 | 1.2 — Taux de couverture des surfaces forestières par le ciblage territorial | Secondaire | ≥ 30 % | Maximisation |
| O2 | 2.1 — Taux de captation des départs de feu par le seuil de surveillance | Principal | ≥ 80 % | Maximisation |
| O2 | 2.2 — Taux de mobilisation prévisionnelle du dispositif de surveillance | Secondaire | ≤ 40 % | Minimisation |
| O3 | 3.1 — Taux de couverture temporelle des départs de feu | Principal | ≥ 80 % | Maximisation |
| O3 | 3.2 — Taux de couverture des journées à danger élevé | Secondaire | ≥ 90 % | Maximisation |
| O4 | 4.1 — Taux de couverture géographique des départs de feu | Principal (proxy) | ≥ 90 % | Maximisation |

---

# Métriques complémentaires

Les métriques descriptives suivantes sont conservées
pour alimenter le calcul et l'interprétation des KPI :

| Métrique | Utilité | KPI associé |
|---|---|---|
| Nombre moyen annuel de départs de feu par commune | Identifier les communes prioritaires | 1.1 |
| Part de la surface forestière par commune | Caractériser l'exposition forestière | 1.2 |
| Taux de départs de feu par niveau de danger | Analyser la relation entre le danger météorologique et les départs de feu | 2.1 |
| Nombre de journées-départements nécessitant une surveillance renforcée | Estimer la charge potentielle de surveillance | 2.2 |
| Indice de saisonnalité des départs de feu | Identifier les mois prioritaires | 3.1 |
| Nombre de journées-départements de danger supérieur ou égal à N par mois | Identifier les périodes de danger élevé | 3.2 |
| Distance entre les départs de feu et les points d'appui | Identifier les secteurs potentiellement insuffisamment couverts | 4.1 |

---

# Conditions de validation et garde-fous généraux

- Les cibles chiffrées sont des hypothèses de travail et
  ne constituent pas des normes officielles du SDIS.

- Les cibles doivent être validées avec le SDIS 31 avant
  l'évaluation définitive des performances.

- Les seuils, les périodes et les paramètres doivent être
  fixés avant l'observation des résultats.

- Les communes et les mois prioritaires doivent être
  sélectionnés sur une période d'apprentissage et évalués
  sur une période historique distincte.

- Le nombre de communes prioritaires doit rester constant
  lors de la comparaison des performances du KPI 1.1.

- Les KPI 1.1 et 1.2 doivent être interprétés conjointement.

- Les KPI 2.1 et 2.2 doivent être interprétés conjointement
  afin de trouver un équilibre entre la captation des
  départs de feu et la charge de surveillance.

- Le nombre maximal de mois prioritaires doit être fixé
  avant le calcul des KPI 3.1 et 3.2.

- La date de référence des prévisions météorologiques
  à J+1 doit être correctement alignée avec la date
  des départs de feu.

- La distance X du KPI 4.1 doit rester constante lors
  de la comparaison des scénarios.

- Un dénominateur nul doit produire une valeur non
  calculable et non un taux de 0 %.

- Les volumes absolus et les taux de complétude des
  données doivent accompagner les KPI.

- Les KPI mesurent la performance potentielle du ciblage
  et de la planification, et non l'efficacité opérationnelle
  réelle des interventions du SDIS.

- La faisabilité du KPI 4.1 reste conditionnée par
  l'identification d'une source fiable des points d'appui.

- Les propriétaires des KPI doivent être validés avec
  l'équipe projet.
