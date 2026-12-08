## KPI 1.1 (principal) — Nombre moyen annuel de départs de feu par commune

| Critère RACER | Justification |
|---|---|
| R — Relevant (Pertinent) | Cet indicateur permet d'identifier les communes de Haute-Garonne où les départs de feu sont les plus fréquents afin d'orienter les ressources humaines et matérielles du SDIS 31 vers les zones prioritaires. |
| A — Accepted (Accepté) | L'indicateur répond directement aux besoins exprimés dans la commande du SDIS 31. Il est compréhensible par les décideurs et les acteurs opérationnels. Son acceptation reste à confirmer auprès des parties prenantes. |
| C — Credible (Crédible) | L'indicateur repose sur les données historiques de la BDIFF, une source institutionnelle. Sa fiabilité dépend de la qualité et de la complétude des données collectées. |
| E — Easy (Facile) | Le calcul est simple : il suffit de diviser le nombre total de départs de feu par commune par le nombre d'années étudiées. Le résultat est facilement exploitable dans Power BI. |
| R — Robust (Robuste) | L'utilisation d'une période de dix ans (2016-2025) permet de limiter l'influence des variations annuelles exceptionnelles. La robustesse nécessite toutefois de contrôler les doublons, les données manquantes et la stabilité des codes communes. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données.
Il constitue un indicateur d'aide à la décision pour identifier
les communes prioritaires en matière de prévention et de
surveillance des feux de forêt.

## KPI 1.2 (secondaire) — Part de la surface forestière par commune

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'identifier les communes présentant une forte proportion de surface forestière. Il complète le KPI 1.1 en apportant un contexte géographique utile à la priorisation des zones de surveillance. |
| A — Accepté (Accepted) | L'indicateur répond aux besoins du SDIS 31 concernant l'identification des zones à surveiller. Son expression en pourcentage facilite sa compréhension par les décideurs. Son acceptation reste à confirmer auprès des parties prenantes. |
| C — Crédible (Credible)| L'indicateur peut s'appuyer sur deux sources institutionnelles de l'IGN : la BD Forêt V2 pour les surfaces forestières et Admin Express pour les limites administratives des communes. |
| E — Easy (Facile) | Le calcul consiste à diviser la surface forestière par la surface totale de la commune, puis à multiplier le résultat par 100. Une préparation géographique des données est toutefois nécessaire avant le calcul. |
| R — Robuste (Robust) | L'utilisation d'un pourcentage permet de comparer des communes de tailles différentes. La robustesse dépend toutefois de la précision des données géographiques, de leur actualité et de la qualité des jointures spatiales. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données
géographiques. Il complète le KPI principal en permettant
de contextualiser la fréquence des départs de feu selon
l'occupation forestière de chaque commune.

## KPI 2.1 (principal) — Taux de départs de feu par niveau de danger

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'identifier le niveau de danger à partir duquel la fréquence des départs de feu augmente significativement. Il aide le SDIS 31 à définir un seuil de déclenchement de la surveillance renforcée. |
| A — Accepté (Accepted) | L'indicateur répond directement à la commande du SDIS 31 concernant le renforcement de la surveillance selon le niveau de danger. Son acceptation reste à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur peut s'appuyer sur deux sources institutionnelles : la BDIFF pour les départs de feu et les archives de la Météo des forêts de Météo-France pour les niveaux de danger. |
| E — Easy (Facile) | Le calcul consiste à diviser le nombre de départs de feu associés à chaque niveau de danger par le nombre de journées-départements correspondant à ce niveau. Une jointure par date et département est nécessaire. |
| R — Robuste (Robust) | La prise en compte du nombre de journées-départements par niveau de danger permet de comparer les niveaux malgré leurs fréquences différentes. La robustesse dépend toutefois de la complétude des données historiques, de la qualité des jointures et de la taille des échantillons. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données.
Il constitue un indicateur principal d'aide à la décision
pour déterminer le seuil de danger à partir duquel le SDIS 31
pourrait renforcer ses dispositifs de surveillance.

## KPI 2.2 (secondaire) — Part des journées nécessitant une surveillance renforcée

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'estimer la proportion de journées nécessitant un renforcement de la surveillance. Il aide le SDIS 31 à anticiper les besoins en ressources humaines, matérielles et financières. |
| A — Accepté (Accepted) | L'indicateur répond aux besoins du SDIS 31 concernant la planification des dispositifs de surveillance et la gestion des ressources disponibles. Son acceptation reste à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur s'appuie sur les données historiques de la Météo des forêts, produites par Météo-France, ainsi que sur le seuil de danger retenu pour déclencher une surveillance renforcée. |
| E — Easy (Facile) | Le calcul consiste à diviser le nombre de journées atteignant ou dépassant le seuil de danger retenu par le nombre total de journées étudiées, puis à multiplier le résultat par 100. |
| R — Robuste (Robust) | L'expression en pourcentage permet de comparer différentes périodes. La robustesse dépend toutefois de la complétude des données météorologiques, de la stabilité du seuil retenu et de la représentativité de la période étudiée. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données.
Il complète le KPI 2.1 en permettant d'estimer les besoins
de surveillance renforcée et d'anticiper la mobilisation
des ressources du SDIS 31.

## KPI 3.1 (principal) — Indice de saisonnalité des départs de feu

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'identifier les mois durant lesquels les départs de feu sont les plus fréquents. Il aide le SDIS 31 à anticiper les périodes à risque et à adapter la mobilisation de ses ressources. |
| A — Accepté (Accepted) | L'indicateur répond aux besoins du SDIS 31 concernant la préparation de la saison estivale et la planification des dispositifs de surveillance. Son acceptation reste à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur s'appuie sur les données historiques de la BDIFF, notamment les dates des départs de feu, permettant d'analyser leur répartition mensuelle. |
| E — Easy (Facile) | Le calcul consiste à comparer le nombre moyen de départs de feu pour chaque mois au nombre moyen mensuel de départs de feu sur l'ensemble de la période étudiée. Les résultats sont facilement visualisables dans Power BI. |
| R — Robuste (Robust) | L'utilisation de données historiques sur plusieurs années permet de limiter l'influence des variations exceptionnelles d'une année à l'autre. La robustesse dépend toutefois de la complétude des données, de la représentativité de la période étudiée et de la qualité des dates enregistrées. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données.
Il permet d'identifier les périodes de forte activité des feux
de forêt et d'améliorer la planification des ressources et
des dispositifs de surveillance du SDIS 31.

## KPI 3.2 (secondaire) — Jours d'indice supérieur ou égal à N par mois

| Critère RACER | Justification |
|---|---|
| R — Pertinent (Relevant) | Cet indicateur permet d'identifier les mois durant lesquels le niveau de danger atteint ou dépasse régulièrement le seuil N. Il aide le SDIS 31 à anticiper les périodes nécessitant une surveillance renforcée. |
| A — Accepté (Accepted) | L'indicateur répond aux besoins du SDIS 31 en matière de prévention des incendies et de planification des ressources. Son acceptation reste à confirmer auprès des parties prenantes. |
| C — Crédible (Credible) | L'indicateur s'appuie sur les données historiques de la Météo des forêts, produites par Météo-France, qui permettent de connaître les niveaux de danger journaliers. |
| E — Easy (Facile) | Le calcul consiste à compter, pour chaque mois, le nombre de jours durant lesquels l'indice de danger est supérieur ou égal au seuil N. Les résultats sont facilement visualisables dans Power BI. |
| R — Robuste (Robust) | L'utilisation d'un seuil clairement défini et d'une méthode de calcul identique pour chaque mois garantit la cohérence des résultats. La robustesse dépend toutefois de la complétude des données météorologiques, de la pertinence du seuil N et du nombre de jours observés par mois. |

### Conclusion

Ce KPI répond aux critères RACER sous réserve de la validation
par les parties prenantes et des contrôles qualité des données.
Il complète le KPI 3.1 en permettant de comparer la saisonnalité
des départs de feu avec les périodes de danger élevé et
d'anticiper les besoins de surveillance du SDIS 31.

