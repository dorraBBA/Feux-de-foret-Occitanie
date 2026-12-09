# Recommandations opérationnelles — SDIS Occitanie

Ces recommandations sont élaborées à partir des trois objectifs et des KPIs.
Elles s'appuient sur les données disponibles dans Supabase et sur les sources du projet : BDIFF, IGN BD Forêt V2, IGN Admin Express et archives de la Météo des forêts.
L'objectif est de transformer les résultats de l'analyse en propositions d'aide à la décision pour le SDIS 31, en distinguant les résultats démontrés par les données, les scénarios à tester et les décisions qui nécessitent une validation opérationnelle.
Les bénéfices opérationnels et les scénarios ci-dessous sont exprimés avec les indicateurs historiques disponibles pour la Haute-Garonne. Le tableau HTML fourni présente des résultats régionaux d'Occitanie : ils ne sont pas extrapolés au SDIS 31. Ces chiffres sont des repères de scénario, pas des gains causés par les recommandations. Le ROI financier reste non quantifiable sans économies monétaires locales vérifiées.

---

## Objectif 1 — Optimiser le ciblage territorial des actions de prévention et de surveillance

**Résultat recherché :** identifier les communes de Haute-Garonne présentant une exposition historique importante aux départs de feu et proposer un ciblage territorial adapté.

**Constat issu des données :**

Sur la période 2016–2025, la table BDIFF contient 76 départs de feu en Haute-Garonne. Les 10 communes les plus concernées représentent environ 29 % des départs de feu recensés et 6,72 % de la surface forestière départementale.

Ces résultats sont inférieurs aux cibles SMART de 50 % des départs de feu et de 30 % des surfaces forestières. Le classement comporte également plusieurs communes à égalité, ce qui invite à ne pas considérer le classement des 10 premières communes comme définitif.

| N° | Recommandation opérationnelle | Mise en œuvre concrète | KPI associés | Résultat attendu | Coût estimé | Bénéfices attendus | ROI financier estimé |
|---|---|---|---|---|---|---|---|
| R1.1 | Comparer plusieurs scénarios de sélection des communes prioritaires. | Classer les communes selon leur nombre de départs de feu sur 2016–2025. Comparer les scénarios de ciblage à 10, 15 et 20 communes. Calculer pour chacun la proportion de départs de feu couverts. | KPI 1.1 | Identifier le nombre de communes permettant d'obtenir la meilleure couverture historique sans élargir inutilement le périmètre de surveillance. | Apport initial : 984–1 640 €<br>**Coût annuel récurrent** : 164–328 € | Référence Haute-Garonne : 22/76 départs, soit 28,95 %, dans les 10 communes les plus touchées. Couverture des scénarios 15 et 20 à calculer. | Non quantifiable en € : aucun coût évité ou gain de temps mesuré. |
| R1.2 | Intégrer la couverture forestière dans le choix des communes prioritaires. | Croiser les résultats BDIFF avec les surfaces forestières par commune issues de la BD Forêt V2. Calculer la part de la surface forestière départementale incluse dans chaque scénario de ciblage. | KPI 1.1 et 1.2 | Éviter de sélectionner uniquement les communes ayant enregistré le plus de départs de feu, sans tenir compte des enjeux forestiers. | Apport initial : 984–1 640 €<br>**Coût annuel récurrent** : 164–328 € | Les 10 communes couvrent 6,72 % de la surface forestière, contre une cible de 30 %; écart de 23,28 points à combler ou à réévaluer. | Non quantifiable en € : surface ciblée ne se convertit pas en économie sans données de coûts et d'effet. |
| R1.3 | Produire une cartographie des communes et secteurs à examiner en priorité. | Utiliser les limites communales d'Admin Express pour représenter les départs de feu historiques, les communes sélectionnées et les surfaces forestières. Faire ressortir les communes cumulant une fréquence historique importante et une couverture forestière significative. | KPI 1.1 et 1.2 | Fournir au SDIS une représentation territoriale facilitant l'identification des secteurs à examiner pour les actions de prévention et de surveillance. | Apport initial : 1 435–2 460 €<br>**Coût annuel récurrent** : 246–410 € | La carte pourra situer les 22 départs historiques des 10 communes prioritaires et les 6,72 % de forêt concernés; usage et décisions induites à suivre. | Non quantifiable en € : aucun temps de décision ou coût évité mesuré. |
| R1.4 | Actualiser périodiquement le classement territorial. | Ajouter les nouveaux départs de feu disponibles, recalculer les indicateurs et comparer les classements d'une période à l'autre. Vérifier si les communes prioritaires restent pertinentes. | KPI 1.1 et 1.2 | Éviter de conserver un ciblage fondé uniquement sur des tendances historiques devenues moins représentatives. | Apport initial : 164–328 €<br>**Coût annuel récurrent** : 492–984 € | La référence actuelle couvre 10 ans (2016–2025); évolution annuelle du classement et délai de mise à jour restent à mesurer. | Non quantifiable en € : temps actuel d'actualisation et heures économisées inconnus. |

**Précaution opérationnelle :** le classement historique des communes ne suffit pas à définir des circuits de patrouille. La localisation précise des départs de feu, l'accessibilité des secteurs, les moyens disponibles et l'expertise du SDIS doivent être pris en compte avant de proposer des itinéraires ou des fréquences de patrouille.

---

## Objectif 2 — Optimiser le seuil de déclenchement de la surveillance météorologique

**Résultat recherché :** identifier un seuil de danger météorologique permettant de repérer une part importante des départs de feu, tout en limitant la charge prévisionnelle de surveillance.

**Constat issu des données :**

Le croisement réalisé entre BDIFF et les archives de la Météo des forêts pour 2024–2025 permet d'associer 559 départs de feu sur 885 à une donnée météorologique exploitable.

Parmi les départs de feu associés à une donnée météo :
- Le seuil J+1 supérieur ou égal à 2 en capte environ 85,87 %.
- Le seuil J+1 supérieur ou égal à 3 en capte environ 36,49 %.
- Le seuil J+1 égal à 4 en capte environ 1,43 %.

Le seuil J+1 supérieur ou égal à 2 concerne environ 33,78 % des journées-départements météorologiques étudiées.

Le seuil 2 constitue donc un candidat intéressant au regard des cibles des KPI 2.1 et 2.2. Il ne peut toutefois pas être considéré comme définitivement validé, car une partie des départs de feu ne dispose pas de correspondance météorologique exploitable.

| N° | Recommandation opérationnelle | Mise en œuvre concrète | KPI associés | Résultat attendu | Coût estimé | Bénéfices attendus | ROI financier estimé |
|---|---|---|---|---|---|---|---|
| R2.1 | Comparer les seuils météorologiques 2, 3 et 4. | Pour chaque seuil, calculer le taux de captation des départs de feu disposant d'une donnée météorologique exploitable et la proportion des journées-départements dépassant ce seuil. Comparer les résultats sur un périmètre temporel identique. | KPI 2.1 et 2.2 | Identifier le seuil offrant le meilleur compromis entre captation des départs de feu et charge prévisionnelle de surveillance. | Apport initial : 984–1 640 €<br>**Coût annuel récurrent** : 246–410 € | Scénario historique 2024–2025 : passer de ≥2 à ≥3 ramènerait les jours concernés de 33,5 à 5,5/an, soit 28 jours-départements/an de moins. En contrepartie, 3 feux observés au niveau 2 sur 56 jours donnent un indicateur très incertain de 1,5 feu/an potentiellement non couvert. Seuil actuel non confirmé. | Non quantifiable en € : les jours ne sont pas des mobilisations réelles et leur coût n'est pas fourni. |
| R2.2 | Proposer une grille d'aide à la décision selon le niveau de danger. | Construire une grille distinguant les niveaux de vigilance, de préparation et de surveillance renforcée. Associer à chaque niveau des propositions d'actions à faire valider par le SDIS 31. | KPI 2.1 et 2.2 | Faciliter l'interprétation des niveaux météorologiques et harmoniser la préparation des dispositifs de surveillance. | Apport initial : 820–1 435 €<br>**Coût annuel récurrent** : 164–328 € | La série départementale 2024–2025 ne compte que 4 feux appariés à la météo (3 au niveau 2, 1 au niveau 1); cela justifie une grille testable, mais pas une validation statistique. | Non quantifiable en € : délai de décision et coûts de mobilisation non mesurés. |
| R2.3 | Croiser le niveau de danger météorologique avec l'exposition territoriale. | Associer les niveaux de danger aux communes identifiées comme prioritaires dans l'objectif 1. Étudier les situations où un niveau de danger élevé concerne des territoires présentant une exposition historique importante. | KPI 1.1, 2.1 et 2.2 | Proposer un ciblage territorial plus précis lorsque plusieurs facteurs de risque sont réunis. | Apport initial : 984–1 640 €<br>**Coût annuel récurrent** : 328–492 € | Le croisement local ne porte que sur 4 feux appariés en 2024–2025; nombre de jours où danger et exposition se cumulent à calculer sur une série plus longue. | Non quantifiable en € : aucune économie attribuable à ce ciblage n'est mesurée. |
| R2.4 | Mettre en place un tableau de suivi des niveaux de danger. | Exploiter les archives disponibles pour construire un historique des niveaux de danger par département et par jour. Prévoir une alimentation par les données météorologiques actualisées si le tableau doit être utilisé en suivi opérationnel quotidien. | KPI 2.1 et 2.2 | Donner au SDIS une vision synthétique des périodes de danger et faciliter le suivi des seuils retenus. | Apport initial : 1 435–2 460 €<br>**Coût annuel récurrent** : 492–820 € | Le suivi doit notamment rendre visibles les 4 événements locaux appariés et mesurer la complétude; taux local non calculable sans dénominateur harmonisé. | Non quantifiable en € : temps de compilation économisé non mesuré. |

**Précautions opérationnelles :**
- Les 326 départs de feu sans correspondance météorologique exploitable dans le croisement doivent être analysés. Ils ne doivent pas être considérés comme des départs de feu survenus lors de journées sans danger.
- Le niveau J+1 est une prévision et non une mesure du danger réellement observé au lieu du départ de feu.
- Le taux de mobilisation du KPI 2.2 représente une charge prévisionnelle en journées-départements, et non le nombre réel d'agents mobilisés.
- Si aucun seuil ne respecte simultanément les deux cibles SMART, il faut présenter les compromis possibles plutôt que forcer le choix d'un seuil.

**Décision proposée :** étudier en priorité le seuil J+1 supérieur ou égal à 2, puis le comparer aux seuils 3 et 4 avant toute proposition de validation au SDIS 31.

---

## Objectif 3 — Optimiser la planification saisonnière des moyens de surveillance

**Résultat recherché :** identifier les périodes de l'année concentrant les départs de feu et adapter le calendrier prévisionnel de surveillance à la saisonnalité des incendies et du danger météorologique.

**Constat issu des données :**

L'analyse BDIFF sur la période 2020–2025, pour les 13 départements d'Occitanie, recense 3 555 départs de feu.

Les résultats montrent que :
- Juin, juillet et août concentrent environ 52,74 % des départs de feu.
- Les six mois les plus contributeurs en concentrent environ 76,20 %.
- Les sept mois les plus contributeurs en concentrent environ 82,50 %.

Ainsi, un calendrier limité à trois ou quatre mois ne permet pas d'atteindre la cible de 80 % dans le scénario étudié. Un calendrier de sept mois dépasse cette cible, mais il reste à vérifier si cette durée et la répartition de ces mois sont compatibles avec les contraintes opérationnelles.

| N° | Recommandation opérationnelle | Mise en œuvre concrète | KPI associés | Résultat attendu | Coût estimé | Bénéfices attendus | ROI financier estimé |
|---|---|---|---|---|---|---|---|
| R3.1 | Comparer plusieurs scénarios de calendrier saisonnier. | Analyser le nombre et la proportion de départs de feu par mois sur 2020–2025. Comparer des calendriers de 3, 4, 6 et 7 mois prioritaires. Calculer le taux de couverture des départs de feu pour chaque scénario. | KPI 3.1 | Identifier la durée de surveillance permettant de couvrir une part importante des départs de feu historiques. | Apport initial : 492–820 €<br>**Coût annuel récurrent** : 164–328 € | En Haute-Garonne, juillet–septembre concentrent 38/76 départs, soit 50 % sur 2016–2025; les scénarios de 4, 6 et 7 mois restent à calculer localement. | Non quantifiable en € : fréquence historique seule ne chiffre pas un coût évité. |
| R3.2 | Construire un calendrier prévisionnel des périodes prioritaires. | Représenter les mois retenus dans un calendrier annuel en distinguant les périodes de préparation, les périodes prioritaires et les périodes de vigilance complémentaire. | KPI 3.1 | Faciliter l'anticipation des périodes sensibles et la préparation des moyens de surveillance. | Apport initial : 410–738 €<br>**Coût annuel récurrent** : 164–328 € | Repère de planification local : juillet–septembre couvrent 50 % des départs historiques (38/76); calendrier opérationnel à valider selon les moyens disponibles. | Non quantifiable en € : temps de planification économisé non mesuré. |
| R3.3 | Vérifier l'adéquation du calendrier avec les journées de danger élevé. | Croiser les mois prioritaires retenus avec les archives de la Météo des forêts. Utiliser le seuil de danger supérieur ou égal à 3 pour calculer la proportion des journées-départements à danger élevé couvertes par le calendrier. | KPI 3.1 et 3.2 | Vérifier que le calendrier couvre non seulement les mois où les départs de feu sont fréquents, mais également les périodes présentant un danger météorologique élevé. | Apport initial : 656–1 148 €<br>**Coût annuel récurrent** : 246–410 € | Référence locale 2024–2025 : environ 5,5 jours-départements/an au niveau ≥3; leur répartition mensuelle et leur couverture par le calendrier restent à calculer. | Non quantifiable en € : coûts et mobilisations réelles non documentés. |
| R3.4 | Prévoir une surveillance adaptable en dehors des mois prioritaires. | Proposer un dispositif de vigilance complémentaire lorsque les prévisions météorologiques indiquent un danger élevé en dehors du calendrier prioritaire. Les modalités de déclenchement doivent être définies et validées par le SDIS. | KPI 3.1 et 3.2 | Éviter qu'un calendrier saisonnier fixe laisse sans vigilance des périodes présentant un danger météorologique important. | Apport initial : 328–656 €<br>**Coût annuel récurrent** : 164–328 € | Jusqu'à 5,5 jours/an au niveau ≥3 sont observés dans la référence locale; le nombre survenant hors mois prioritaires est inconnu et doit être extrait avant de fixer une règle adaptative. | Non quantifiable en € : bénéfices et coûts des mobilisations additionnelles inconnus. |

**Précautions opérationnelles :**
- Les mois prioritaires doivent être identiques pour le calcul des KPI 3.1 et 3.2.
- Le seuil de danger élevé doit être fixé avant l'évaluation du calendrier.
- Le KPI 3.2 doit être calculé uniquement sur les périodes couvertes par les archives météorologiques disponibles.
- Les mois sans données météorologiques ne doivent pas être considérés comme des mois sans danger.
- Une journée à danger élevé sans départ de feu ne constitue pas automatiquement une fausse alerte.

**Décision proposée :** comparer les calendriers de 3, 4, 6 et 7 mois, puis retenir un scénario qui respecte au mieux la cible de couverture temporelle tout en restant compatible avec les capacités du SDIS 31.

---

## Synthèse des recommandations prioritaires

| Objectif | Action prioritaire | Livrable concret | Impact attendu |
|---|---|---|---|
| 1 — Ciblage territorial | Comparer les scénarios de sélection de 10, 15 et 20 communes. | Classement des communes et carte des communes prioritaires intégrant les surfaces forestières. | Améliorer le ciblage géographique des actions de prévention et de surveillance. |
| 2 — Seuil météorologique | Comparer les seuils 2, 3 et 4 et étudier en priorité le seuil 2. | Tableau comparatif des taux de captation et de mobilisation prévisionnelle, accompagné d'une grille d'aide à la décision. | Identifier un compromis entre couverture des départs de feu et charge prévisionnelle de surveillance. |
| 3 — Planification saisonnière | Comparer les calendriers de 3, 4, 6 et 7 mois et vérifier leur couverture des journées à danger élevé. | Calendrier saisonnier comparatif intégrant les départs de feu historiques et les niveaux de danger météorologique. | Améliorer l'anticipation et la répartition saisonnière des moyens de surveillance. |

---

## Contribution des recommandations aux objectifs SMART

| Objectif | Cible | Contribution des recommandations |
|---|---|---|
| 1 | Les 10 communes prioritaires doivent concentrer au moins 50 % des départs de feu historiques et représenter au moins 30 % des surfaces forestières départementales. | La comparaison de plusieurs scénarios de ciblage permet de vérifier si ces deux cibles sont atteignables avec 10 communes ou si un élargissement est nécessaire. Les résultats actuels montrent que les 10 premières communes ne suffisent pas à atteindre les cibles. |
| 2 | Capter au moins 80 % des départs de feu disposant d'une donnée météorologique exploitable, tout en limitant à 40 % la proportion de journées-départements dépassant le seuil retenu. | La comparaison des seuils météorologiques permet d'identifier le meilleur compromis. Le seuil 2 constitue un candidat prometteur sur l'échantillon exploitable, mais nécessite une vérification de la complétude des données et de sa stabilité. |
| 3 | Couvrir au moins 80 % des départs de feu avec les mois prioritaires et au moins 90 % des journées-départements à danger élevé. | La comparaison de plusieurs calendriers permet d'identifier les mois à retenir et de vérifier leur adéquation avec les périodes de danger météorologique. Le scénario de sept mois dépasse 80 % de couverture historique des départs de feu dans l'analyse réalisée. |
