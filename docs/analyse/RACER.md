## KPI 1.1 (principal) — Taux de concentration des départs de feu dans les communes prioritaires

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'évaluer la pertinence du ciblage territorial en mesurant la proportion des départs de feu concentrés dans les 10 communes prioritaires de Haute-Garonne. La cible proposée de 50 % permet d'évaluer l'atteinte de l'objectif 1. |
| A — Accepté (Accepted) | L'indicateur répond aux besoins du SDIS 31 concernant la priorisation des zones de prévention et de surveillance. Son expression en pourcentage facilite sa compréhension. La cible et son acceptation restent à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur repose sur les données historiques de la BDIFF et sur les données administratives d'Admin Express, deux sources institutionnelles permettant d'identifier les départs de feu et les communes concernées. |
| E — Facile (Easy) | Le calcul consiste à diviser le nombre de départs de feu enregistrés dans les communes prioritaires par le nombre total de départs de feu en Haute-Garonne, puis à multiplier le résultat par 100. Le résultat est facilement exploitable dans Power BI. |
| R — Robuste (Robust) | L'utilisation d'une période de dix ans (2016–2025) permet de limiter l'influence des variations annuelles. La robustesse dépend de la complétude des données, du volume de départs de feu et de la stabilité du classement des communes. Le nombre de communes prioritaires doit être fixé avant l'évaluation. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données.
Il permet d'évaluer la pertinence du ciblage territorial en
comparant la concentration des départs de feu dans les communes
prioritaires à la cible proposée de 50 %.


## KPI 1.2 (secondaire) — Taux de couverture des surfaces forestières par le ciblage territorial

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'évaluer la proportion de la surface forestière départementale couverte par le ciblage des communes prioritaires. Il complète le KPI 1.1 avec une cible proposée de couverture forestière de 30 %. |
| A — Accepté (Accepted) | L'indicateur répond aux besoins du SDIS 31 concernant la priorisation des territoires forestiers. Son expression en pourcentage facilite son interprétation par les décideurs. Son acceptation et sa cible restent à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur repose sur deux sources institutionnelles de l'IGN : la BD Forêt V2 pour les surfaces forestières et Admin Express pour les limites administratives des communes. |
| E — Facile (Easy) | Le calcul consiste à diviser la surface forestière totale des communes prioritaires par la surface forestière totale de Haute-Garonne, puis à multiplier le résultat par 100. Une préparation géographique des données est nécessaire. |
| R — Robuste (Robust) | L'utilisation d'un périmètre territorial commun et d'une méthode de calcul identique garantit la cohérence des comparaisons. La robustesse dépend de la précision des données géographiques, de leur millésime et de la qualité des jointures spatiales. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données
géographiques. Il complète le KPI 1.1 en évaluant la couverture
forestière des communes prioritaires par rapport à la cible
proposée de 30 %.


## KPI 2.1 (principal) — Taux de captation des départs de feu par le seuil de surveillance retenu

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'évaluer la capacité du seuil de danger retenu à identifier les journées-départements durant lesquelles des départs de feu sont observés. La cible proposée de 80 % permet d'évaluer la pertinence du seuil de déclenchement de la surveillance renforcée. |
| A — Accepté (Accepted) | L'indicateur répond directement à la commande du SDIS 31 concernant le déclenchement de la surveillance renforcée selon le niveau de danger. Le seuil retenu, la cible et l'acceptation de l'indicateur restent à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur repose sur deux sources institutionnelles : la BDIFF pour les départs de feu et les archives de la Météo des forêts de Météo-France pour les niveaux de danger. |
| E — Facile (Easy) | Le calcul consiste à diviser le nombre de départs de feu associés à un niveau de danger supérieur ou égal au seuil N par le nombre total de départs de feu disposant d'une donnée météorologique exploitable, puis à multiplier le résultat par 100. Une jointure par date et département est nécessaire. |
| R — Robuste (Robust) | L'utilisation d'une méthode de calcul identique pour les différents seuils permet de comparer leurs performances. La robustesse dépend de la complétude des données, de la qualité des jointures, de l'alignement des prévisions J+1 et du nombre de départs de feu observés. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données.
Il constitue un indicateur principal d'aide à la décision
permettant de déterminer un seuil de surveillance visant
à capter au moins 80 % des départs de feu historiques.


## KPI 2.2 (secondaire) — Taux de mobilisation prévisionnelle du dispositif de surveillance

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'évaluer la proportion de journées-départements nécessitant une surveillance renforcée selon le seuil retenu. Il complète le KPI 2.1 en fixant une cible maximale de mobilisation prévisionnelle de 40 %. |
| A — Accepté (Accepted) | L'indicateur répond aux besoins du SDIS 31 concernant la planification des dispositifs de surveillance et la gestion des ressources disponibles. Son acceptation et la cible maximale restent à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur repose sur les données historiques de la Météo des forêts, produites par Météo-France, ainsi que sur le seuil de danger retenu pour déclencher la surveillance renforcée. |
| E — Facile (Easy) | Le calcul consiste à diviser le nombre de journées-départements atteignant ou dépassant le seuil N par le nombre total de journées-départements disposant d'un niveau de danger renseigné, puis à multiplier le résultat par 100. |
| R — Robuste (Robust) | L'utilisation d'un pourcentage permet de comparer différents seuils et différentes périodes. La robustesse dépend de la complétude des données météorologiques, de la représentativité de la période étudiée et de l'utilisation du même seuil que le KPI 2.1. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données.
Il complète le KPI 2.1 en permettant de rechercher un équilibre
entre la captation des départs de feu et la limitation de la
mobilisation prévisionnelle à 40 % des journées-départements.
Il constitue un indicateur prévisionnel et non une mesure
de la mobilisation réelle des effectifs.


## KPI 3.1 (principal) — Taux de couverture temporelle des départs de feu par les mois prioritaires

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'évaluer la pertinence du calendrier saisonnier de surveillance en mesurant la proportion des départs de feu enregistrés pendant les mois prioritaires. La cible proposée de 80 % permet d'évaluer l'atteinte de l'objectif 3. |
| A — Accepté (Accepted) | L'indicateur répond aux besoins du SDIS 31 concernant la préparation des périodes à risque et la planification des dispositifs de surveillance. La cible, le nombre de mois prioritaires et l'acceptation de l'indicateur restent à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur repose sur les données historiques de la BDIFF, notamment les dates et les départements des départs de feu, permettant d'analyser leur répartition temporelle en Haute-Garonne et en Occitanie. |
| E — Facile (Easy) | Le calcul consiste à diviser le nombre de départs de feu enregistrés pendant les mois prioritaires par le nombre total de départs de feu enregistrés sur la période étudiée, puis à multiplier le résultat par 100. Les résultats sont facilement visualisables dans Power BI. |
| R — Robuste (Robust) | L'utilisation de données historiques sur plusieurs années (2020–2025) permet de limiter l'influence des variations saisonnières exceptionnelles. La robustesse dépend de la complétude des données, de la stabilité des tendances saisonnières et de la fixation préalable du nombre de mois prioritaires. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données.
Il permet d'évaluer la pertinence du calendrier saisonnier
de surveillance en visant une couverture temporelle d'au moins
80 % des départs de feu historiques.


## KPI 3.2 (secondaire) — Taux de couverture des journées à danger élevé par le calendrier de surveillance

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'évaluer la capacité du calendrier de surveillance à couvrir les journées présentant un niveau de danger supérieur ou égal au seuil N. Il complète le KPI 3.1 avec une cible proposée de couverture de 90 % des journées-départements à danger élevé. |
| A — Accepté (Accepted) | L'indicateur répond aux besoins du SDIS 31 en matière de prévention des incendies et de planification saisonnière des ressources. Son acceptation, le seuil de danger et la cible restent à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur repose sur les données historiques de la Météo des forêts, produites par Météo-France, permettant d'identifier les niveaux de danger journaliers par département. |
| E — Facile (Easy) | Le calcul consiste à diviser le nombre de journées-départements de niveau supérieur ou égal à N incluses dans les mois prioritaires par le nombre total de journées-départements de niveau supérieur ou égal à N sur les saisons étudiées, puis à multiplier le résultat par 100. |
| R — Robuste (Robust) | L'utilisation d'un seuil de danger défini à l'avance et des mêmes mois prioritaires que le KPI 3.1 assure la cohérence de l'évaluation. La robustesse dépend de la complétude des données météorologiques, de la pertinence du seuil et du nombre de saisons disponibles. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données.
Il complète le KPI 3.1 en évaluant la pertinence du calendrier
de surveillance par rapport à une cible de couverture de 90 %
des journées-départements à danger élevé.


## KPI 4.1 (principal) — Taux de couverture géographique des départs de feu par les points d'appui (proxy)

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'évaluer la couverture géographique potentielle des points d'appui en mesurant la proportion des départs de feu historiques situés dans un rayon de 10 km autour du point d'appui le plus proche. La cible proposée est de 90 %. |
| A — Accepté (Accepted) | L'indicateur répond aux besoins du SDIS 31 concernant la répartition territoriale des moyens de prévention et de surveillance. La distance retenue, la cible et le type de point d'appui restent à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur peut s'appuyer sur la BDIFF pour les départs de feu et Admin Express pour la localisation des communes. Sa crédibilité reste conditionnée par l'obtention d'une source géographique fiable des points d'appui. |
| E — Facile (Easy) | Le calcul consiste à diviser le nombre de départs de feu dont le centroïde communal se situe à une distance inférieure ou égale à 10 km du point d'appui le plus proche par le nombre total de départs de feu disposant d'une localisation exploitable, puis à multiplier le résultat par 100. Un traitement géographique est nécessaire. |
| R — Robuste (Robust) | L'utilisation d'une distance de référence et d'une méthode de calcul identique permet de comparer les résultats. La robustesse dépend de la précision des localisations, de la complétude des points d'appui et de la pertinence du rayon retenu. Elle pourra être évaluée par des tests de sensibilité à 5, 10 et 15 km. |

### Conclusion

Ce KPI est pertinent pour évaluer la couverture géographique
potentielle des moyens de prévention et de surveillance par
rapport à la cible proposée de 90 %.

Toutefois, sa conformité aux critères RACER ne peut pas être
entièrement confirmée en l'absence d'une source fiable des
points d'appui. L'indicateur reste donc reporté conformément
à la décision 008 du journal de décisions.
