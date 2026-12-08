# Objectifs SMART et fiches d'indicateurs — SDIS Occitanie

Objectifs SMART de référence : `docs/analyse/objectifs.md`. Chaque fiche suit le modèle du cours : 9 champs, test d'un paramètre, RACER, garde-fous, risque résiduel et rôle dans le jeu d'indicateurs.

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

**Test d'un paramètre :** passer de 10 à 15 communes prioritaires.

- Ce qui change : le taux de concentration des départs de feu augmente ou reste identique si les 10 communes initiales sont conservées. Le périmètre de surveillance et les besoins en ressources peuvent augmenter.
- Ce qui ne change pas : la formule, les données historiques, la période d'analyse et la cible de 50 %.
- Décision : déterminer si l'élargissement à 15 communes apporte un gain de couverture suffisant au regard des moyens supplémentaires nécessaires.

**RACER :**

- Relevant : mesure la pertinence du ciblage territorial des actions de prévention et de surveillance du SDIS 31.
- Accepted : la cible de 50 % et le nombre de communes prioritaires doivent être validés avec le SDIS 31.
- Credible : repose sur les données historiques de la BDIFF, sous réserve de leur complétude et de leur fiabilité.
- Easy : nécessite un classement des communes, un comptage des départs de feu et un calcul de proportion.
- Robust : la robustesse dépend de la période étudiée, de la qualité des données et de la stabilité du classement des communes.

**Garde-fous :**

- Afficher le nombre absolu de départs de feu dans les communes prioritaires et dans l'ensemble du département.
- Fixer le nombre de communes prioritaires avant l'évaluation.
- Séparer la période de sélection des communes de la période d'évaluation du KPI.
- Interpréter le résultat conjointement avec le KPI 1.2.
- Ne pas augmenter artificiellement le nombre de communes pour atteindre la cible sans tenir compte des ressources disponibles.

**Risque résiduel :** les communes historiquement les plus exposées ne sont pas nécessairement celles qui présenteront le risque le plus élevé à l'avenir. Les départs de feu non déclarés peuvent également fausser le classement.

**Rôle dans le jeu :** KPI principal de l'objectif 1. Évalue la performance du ciblage territorial. Le nombre de communes prioritaires constitue un paramètre pilotable, tandis que la répartition des départs de feu constitue un contexte non piloté.

---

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

**Test d'un paramètre :** passer de 10 à 15 communes prioritaires.

- Ce qui change : la proportion de surface forestière incluse dans les communes prioritaires augmente ou reste identique si les communes initiales sont conservées.
- Ce qui ne change pas : la formule, la surface forestière totale du département, les sources géographiques et la cible de 30 %.
- Décision : déterminer si l'élargissement du ciblage permet d'intégrer davantage de surfaces forestières sans dépasser les moyens disponibles.

**RACER :**

- Relevant : complète le KPI 1.1 en évaluant la couverture du patrimoine forestier par le ciblage territorial.
- Accepted : la cible de 30 % et la définition des surfaces forestières doivent être validées avec le SDIS 31.
- Credible : repose sur les données géographiques de l'IGN BD Forêt V2 et d'Admin Express, sous réserve de leur actualité et de leur qualité.
- Easy : nécessite une intersection spatiale et un calcul de proportion des surfaces forestières.
- Robust : dépend du millésime des données géographiques, des types de végétation retenus et de la qualité des géométries.

**Garde-fous :**

- Afficher les surfaces forestières en hectares en complément du pourcentage.
- Préciser le millésime des données géographiques utilisées.
- Fixer les types de végétation inclus dans le calcul.
- Utiliser la même liste de communes prioritaires que pour le KPI 1.1.
- Ne pas assimiler une surface forestière incluse dans le ciblage à une surface effectivement surveillée.
- Interpréter conjointement les KPI 1.1 et 1.2 afin de ne pas privilégier uniquement les communes les plus boisées.

**Risque résiduel :** la couverture des surfaces forestières ne garantit pas une réduction du risque d'incendie. L'ancienneté des données géographiques peut entraîner une surestimation ou une sous-estimation de la couverture actuelle.

**Rôle dans le jeu :** KPI secondaire de l'objectif 1. Complète le KPI 1.1 en évaluant la couverture forestière du ciblage. La sélection des communes est pilotable, tandis que la répartition des surfaces forestières constitue un contexte non piloté.


# Objectif 2 — Optimiser le seuil de déclenchement de la surveillance météorologique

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

**Test d'un paramètre :** passer le seuil N de 3 (danger élevé) à 2 (danger modéré).

- Ce qui change : la proportion des départs de feu captés par le seuil augmente ou reste identique. Le nombre de journées nécessitant une surveillance renforcée peut également augmenter.
- Ce qui ne change pas : les données historiques, les départements étudiés, la formule et la cible de 80 %.
- Décision : retenir le seuil permettant de capter au moins 80 % des départs de feu tout en respectant la contrainte de mobilisation définie par le KPI 2.2.

**RACER :**

- Relevant : mesure la capacité du seuil météorologique à cibler les journées associées aux départs de feu.
- Accepted : le seuil de déclenchement et la cible de 80 % doivent être validés avec le SDIS 31.
- Credible : repose sur le croisement des données BDIFF et des archives de la Météo des forêts, sous réserve d'un alignement correct des dates et des départements.
- Easy : nécessite une jointure entre les deux sources, un filtrage par niveau de danger et un calcul de proportion.
- Robust : dépend de la complétude des archives, du nombre de saisons disponibles et de la stabilité des résultats selon les années.

**Garde-fous :**

- Afficher le nombre absolu de départs de feu captés et non captés par le seuil.
- Afficher la proportion des départs de feu exclus du calcul en raison de données météorologiques manquantes.
- Aligner correctement la date de validité de la prévision J+1 avec la date du départ de feu.
- Fixer les seuils candidats et la cible avant l'évaluation.
- Évaluer le seuil retenu sur une période distincte de celle utilisée pour sa sélection, si les données le permettent.
- Interpréter obligatoirement le résultat avec le KPI 2.2.
- Ne pas abaisser artificiellement le seuil dans le seul but d'atteindre la cible de 80 %.

**Risque résiduel :** le niveau de danger départemental ne représente pas nécessairement les conditions locales du départ de feu. Certains incendies peuvent également survenir lors de journées présentant un faible danger météorologique.

**Rôle dans le jeu :** KPI principal de l'objectif 2. Mesure la performance du seuil de déclenchement de la surveillance. Le seuil N constitue un paramètre pilotable, tandis que les conditions météorologiques constituent un contexte non piloté.

---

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

**Test d'un paramètre :** passer le seuil N de 3 (danger élevé) à 2 (danger modéré).

- Ce qui change : la proportion des journées-départements nécessitant une surveillance renforcée augmente ou reste identique. La charge potentielle de mobilisation peut augmenter.
- Ce qui ne change pas : les archives météorologiques, la période étudiée, les départements, la formule et la cible maximale de 40 %.
- Décision : déterminer si l'augmentation de la charge prévisionnelle est acceptable au regard du gain de captation mesuré par le KPI 2.1.

**RACER :**

- Relevant : permet d'évaluer la charge potentielle de surveillance générée par le seuil météorologique retenu.
- Accepted : la cible maximale de 40 % doit être validée avec le SDIS 31 selon ses capacités humaines, matérielles et budgétaires.
- Credible : repose sur les archives officielles de la Météo des forêts, sous réserve de leur complétude.
- Easy : nécessite un filtrage des journées-départements selon le seuil N et un calcul de proportion.
- Robust : dépend du seuil retenu, de la disponibilité des archives et de la variabilité météorologique entre les saisons.

**Garde-fous :**

- Afficher le nombre absolu de journées-départements nécessitant une surveillance renforcée.
- Distinguer les journées-départements des journées calendaires.
- Utiliser le même seuil N et le même périmètre temporel que pour le KPI 2.1.
- Ne pas assimiler une journée-département dépassant le seuil à une mobilisation réelle des effectifs.
- Ne pas augmenter artificiellement le seuil pour réduire la charge au détriment de la captation des départs de feu.
- Si aucun seuil ne permet d'atteindre simultanément les deux cibles, présenter les compromis possibles au SDIS 31.

**Risque résiduel :** la charge prévisionnelle ne tient pas compte du nombre réel d'agents mobilisés, de la durée de surveillance, des coûts opérationnels et de la mutualisation des ressources entre territoires.

**Rôle dans le jeu :** KPI secondaire et indicateur de contrepoids de l'objectif 2. Limite la charge de surveillance générée par le KPI 2.1. Le seuil N est pilotable, tandis que les conditions météorologiques constituent un contexte non piloté.

---

# Objectif 3 — Optimiser la planification saisonnière des moyens de surveillance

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
**Test d'un paramètre :** passer de 3 à 4 mois prioritaires de surveillance.

- Ce qui change : la proportion des départs de feu couverts par le calendrier augmente ou reste identique si les trois mois initiaux sont conservés. La durée de mobilisation et les besoins en ressources peuvent augmenter.
- Ce qui ne change pas : les données historiques, la formule, les territoires étudiés et la cible de 80 %.
- Décision : déterminer si l'ajout d'un mois de surveillance apporte un gain de couverture suffisant au regard des moyens supplémentaires nécessaires.

**RACER :**

- Relevant : mesure la pertinence du calendrier saisonnier de mobilisation des moyens du SDIS 31.
- Accepted : la cible de 80 % et le nombre maximal de mois prioritaires doivent être validés avec le SDIS 31.
- Credible : repose sur les dates historiques des départs de feu enregistrés dans la BDIFF, sous réserve de leur complétude.
- Easy : nécessite une agrégation mensuelle des départs de feu et un calcul de proportion.
- Robust : dépend du nombre d'années étudiées, du volume de départs de feu et de la stabilité des tendances saisonnières.

**Garde-fous :**

- Afficher le nombre absolu de départs de feu par mois.
- Fixer le nombre maximal de mois prioritaires avant l'évaluation.
- Séparer la période de sélection des mois de la période d'évaluation du calendrier.
- Comparer les territoires sur des périodes identiques.
- Définir un volume minimal de départs de feu avant d'interpréter les résultats.
- Ne pas étendre artificiellement la période de surveillance pour atteindre la cible de 80 %.
- Interpréter conjointement les KPI 3.1 et 3.2.

**Risque résiduel :** les évolutions climatiques et les événements météorologiques exceptionnels peuvent modifier la saisonnalité des départs de feu. Le calendrier historique ne garantit donc pas une couverture équivalente lors des prochaines saisons.

**Rôle dans le jeu :** KPI principal de l'objectif 3. Mesure la performance du calendrier saisonnier de surveillance. Le choix et le nombre de mois prioritaires sont pilotables, tandis que la saisonnalité des incendies constitue un contexte non piloté.

---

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

**Test d'un paramètre :** passer le seuil N de 3 (danger élevé) à 2 (danger modéré).

- Ce qui change : le nombre de journées-départements considérées comme dangereuses augmente ou reste identique. Le numérateur et le dénominateur du KPI peuvent augmenter. Le taux de couverture peut augmenter, diminuer ou rester identique selon la répartition des nouvelles journées prises en compte.
- Ce qui ne change pas : les archives météorologiques, les territoires étudiés, les mois prioritaires, la formule et la cible de 90 %.
- Décision : vérifier si le calendrier de surveillance reste adapté lorsque la définition du niveau de danger est élargie, puis ajuster les mois prioritaires si nécessaire.

**RACER :**

- Relevant : évalue l'adéquation du calendrier saisonnier avec les périodes présentant un danger météorologique important.
- Accepted : le seuil N, la cible de 90 % et le calendrier de surveillance doivent être validés avec le SDIS 31.
- Credible : repose sur les archives officielles de la Météo des forêts, sous réserve de leur complétude et de la bonne interprétation des prévisions à J+1.
- Easy : nécessite un filtrage par niveau de danger, une agrégation mensuelle et un calcul de proportion.
- Robust : dépend du seuil N, du nombre de saisons disponibles et de la variabilité météorologique entre les années.

**Garde-fous :**

- Afficher le nombre absolu de journées-départements à danger élevé couvertes et non couvertes.
- Fixer le seuil N avant l'évaluation.
- Utiliser les mêmes mois prioritaires que pour le KPI 3.1.
- Limiter l'interprétation aux périodes couvertes par les archives météorologiques.
- Ne pas considérer les mois sans données météorologiques comme des mois sans danger.
- Maintenir une durée de surveillance constante lors de la comparaison des calendriers.
- Utiliser la part des journées à danger élevé sans départ de feu comme métrique complémentaire, sans les assimiler automatiquement à de fausses alertes.

**Risque résiduel :** les prévisions météorologiques peuvent surestimer ou sous-estimer le danger réel. Un jour à danger élevé sans départ de feu n'est pas nécessairement une fausse alerte. Des événements exceptionnels peuvent également survenir en dehors des mois prioritaires.

**Rôle dans le jeu :** KPI secondaire de l'objectif 3. Complète le KPI 3.1 en évaluant la couverture météorologique du calendrier de surveillance. Le choix des mois prioritaires est pilotable, tandis que la saison et les conditions météorologiques constituent un contexte non piloté.

---

# Objectif 4 — Optimiser la couverture géographique des moyens de prévention et de surveillance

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

**Test d'un paramètre :** passer la distance maximale X de 10 à 5 km.

- Ce qui change : la proportion des départs de feu considérés comme géographiquement couverts diminue ou reste identique. Le nombre de secteurs potentiellement insuffisamment couverts augmente ou reste identique.
- Ce qui ne change pas : les données historiques, la localisation des points d'appui, la formule, le territoire étudié et la cible de 90 %.
- Décision : évaluer la sensibilité de la couverture géographique à la distance retenue et déterminer, avec le SDIS 31, le rayon de couverture pertinent au regard des contraintes opérationnelles.

**RACER :**

- Relevant : permet d'évaluer la couverture géographique potentielle des départs de feu et d'orienter le redéploiement des points d'appui.
- Accepted : la cible de 90 %, la distance maximale de 10 km et la définition des points d'appui doivent être validées avec le SDIS 31.
- Credible : conditionné par la disponibilité d'une source géographique fiable des points d'appui et par la précision de la localisation des départs de feu.
- Easy : nécessite des données géographiques, un calcul de distance au point d'appui le plus proche et un calcul de proportion. La faisabilité n'est pas encore confirmée.
- Robust : dépend de la distance maximale retenue, de la précision des coordonnées et de la méthode de calcul des distances.

**Garde-fous :**

- Afficher le nombre absolu de départs de feu couverts et non couverts.
- Fixer la distance maximale X avant la comparaison des scénarios.
- Utiliser une définition homogène des points d'appui.
- Afficher la proportion des départs de feu disposant d'une localisation exploitable.
- Préciser si les distances sont calculées depuis les coordonnées réelles ou depuis les centroïdes des communes.
- Ne pas assimiler la distance à vol d'oiseau à une distance routière ou à un délai d'intervention.
- Utiliser la part du territoire située au-delà de X km d'un point d'appui comme indicateur complémentaire.
- Ne pas augmenter artificiellement le rayon de couverture pour atteindre la cible de 90 %.
- Comparer les scénarios de redéploiement à distance X constante.

**Risque résiduel :** la proximité géographique d'un point d'appui ne garantit ni la disponibilité des moyens, ni l'accessibilité du secteur, ni la rapidité d'intervention. L'utilisation des centroïdes communaux peut entraîner une surestimation ou une sous-estimation de la couverture géographique.

**Rôle dans le jeu :** KPI principal de l'objectif 4 et indicateur proxy de la couverture opérationnelle. La localisation des points d'appui constitue un levier potentiellement pilotable par le SDIS 31, tandis que la répartition géographique des départs de feu constitue un contexte non piloté. La distance X est un paramètre d'évaluation et non un levier d'amélioration opérationnelle.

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

# Jeu d'indicateurs 

| Rôle | Indicateur | Cible proposée |
|---|---|---|
| KPI principal (obj. 1) | 1.1 Taux de concentration des départs de feu dans les communes prioritaires | ≥ 50 % |
| KPI secondaire (obj. 1) | 1.2 Taux de couverture des surfaces forestières par le ciblage territorial | ≥ 30 % |
| KPI principal (obj. 2) | 2.1 Taux de captation des départs de feu par le seuil de surveillance retenu | ≥ 80 % |
| KPI secondaire et contrepoids (obj. 2) | 2.2 Taux de mobilisation prévisionnelle du dispositif de surveillance | ≤ 40 % |
| KPI principal (obj. 3) | 3.1 Taux de couverture temporelle des départs de feu par les mois prioritaires | ≥ 80 % |
| KPI secondaire (obj. 3) | 3.2 Taux de couverture des journées à danger élevé par le calendrier de surveillance | ≥ 90 % |
| KPI principal (obj. 4) | 4.1 Taux de couverture géographique des départs de feu par les points d'appui (proxy) | ≥ 90 % |
| Garde-fous | Volume absolu de départs de feu ; nombre de journées-départements ; taux de complétude des données ; part du territoire éloigné des points d'appui ; nombre de communes et de mois prioritaires | — |
| Contexte non piloté | Saisonnalité ; conditions météorologiques ; répartition géographique des départs de feu ; couverture forestière | — |
| Leviers pilotables | Sélection des communes prioritaires ; seuil de surveillance N ; calendrier de mobilisation ; localisation des points d'appui | — |
| Écarté | Corrélation feux / température : aucune décision opérationnelle supplémentaire n'a été identifiée par rapport aux indicateurs météorologiques retenus | — |

**Pré-mortem (à compléter en groupe) :** raisons plausibles d'échec :

1. Données BDIFF incomplètes ou insuffisamment fiables en Haute-Garonne, entraînant des biais dans le ciblage territorial et temporel.
2. Source géographique des points d'appui absente ou imprécise, empêchant le calcul fiable du KPI 4.1.
3. Nombre insuffisant de saisons météorologiques disponibles (2 à 3 saisons), limitant la robustesse et la représentativité des KPI météorologiques.
4. Cibles de performance irréalistes ou incompatibles avec les moyens humains, matériels et budgétaires du SDIS 31.
5. Impossibilité d'atteindre simultanément les cibles de captation des départs de feu (≥ 80 %) et de mobilisation prévisionnelle (≤ 40 %).
6. Biais de sélection lié à l'utilisation des mêmes données pour identifier les communes ou les mois prioritaires et évaluer leur performance.
7. Mauvais alignement des dates des prévisions météorologiques à J+1 avec les dates des départs de feu.
8. Confusion entre la couverture géographique potentielle des points d'appui et leur couverture opérationnelle réelle.
9. Absence de validation des cibles, des seuils et des paramètres par le SDIS 31.

**Conditions de validation :** les cibles proposées constituent des hypothèses de travail et doivent être validées avec le SDIS 31. La faisabilité, la qualité des données et la robustesse des indicateurs doivent être vérifiées avant leur validation définitive.
