# Journal des décisions


## Décision 001 — [Questions analytiques à retenir]

- **Date :** 18-11-2026
- **Auteurs :** Ange , Dorra
- **Question :** Quelles questions analytique retenir ? 
- **Manque :** xx
- **Décision :** Retenir 9 questions 
- **Raison :** Certaines questions répondaient au même problème donc ont été laissées
- **Ce que la décision coûte :**  abandonner des questions
- **Termes du glossaire touchés :**  aucun


## Décision 002 — [A1 : seuils de déclenchement actuels]

- **Date :** 18-11-2026
- **Auteurs :** Ange, Dorra
- **Question :** A1 — Comment sont calculés les seuils actuels de déclenchement des dispositifs renforcés ?
- **Manque :** Aucune source ne donne la méthode ni le seuil du SDIS 31 ; la Météo des forêts fournit seulement `niveau_j1` et `niveau_j2`.
- **Décision :** Collecter
- **Raison :** Demander au SDIS 31 la méthode et le seuil ; la Météo des forêts seule ne suffit pas.
- **Ce que la décision coûte :** Dépend de la réponse du SDIS 31.
- **Termes du glossaire touchés :** aucun


## Décision 003 — [A2 : superficie perdue par feu]

- **Date :** 18-11-2026
- **Auteurs :** Ange, Dorra
- **Question :** A2 — Quelle superficie est perdue à chaque feu ?
- **Manque :** Colonne `Surface` de la BDIFF documentée mais non vérifiée dans le CSV ; définitions différentes avant/après 2023.
- **Décision :** Collecter
- **Raison :** Ouvrir l'export CSV de la BDIFF et vérifier `Surface`.
- **Ce que la décision coûte :** Temps de téléchargement et de nettoyage ; surfaces non comparables entre périodes.
- **Termes du glossaire touchés :** à vérifier (surface, feu de forêt)


## Décision 004 — [A3 : délai de détection]

- **Date :** 18-11-2026
- **Auteurs :** Ange, Dorra
- **Question :** A3 — Combien de temps faut-il pour détecter les départs de feu ?
- **Manque :** Aucune source ne donne l'heure d'arrivée des équipes ; seule l'heure d'alerte (`Alerte`) existe.
- **Décision :** Renoncer au délai réel, approximer avec `Alerte`
- **Raison :** Aucune source ne donne l'arrivée des équipes.
- **Ce que la décision coûte :** On ne mesure pas le délai de détection, seulement le moment de l'alerte.
- **Termes du glossaire touchés :** à vérifier (date d'alerte)


## Décision 005 — [D1 : zones les plus exposées]

- **Date :** 18-11-2026
- **Auteurs :** Ange, Dorra
- **Question :** D1 — Quelles zones de Haute-Garonne sont les plus exposées aux départs de feu ?
- **Manque :** Colonne `Commune` de la BDIFF non vérifiée dans le CSV.
- **Décision :** Collecter
- **Raison :** BDIFF par commune + Admin Express + BD Forêt V2.
- **Ce que la décision coûte :** Temps de téléchargement, nettoyage et jointures ; feux non renseignés sous-estimés.
- **Termes du glossaire touchés :** aucun


## Décision 006 — [D2 : lien niveau de danger / départs de feu]

- **Date :** 18-11-2026
- **Auteurs :** Ange, Dorra
- **Question :** D2 — Quel est le lien entre le niveau de la Météo des forêts et les départs de feu réels ?
- **Manque :** Archives de la Météo des forêts disponibles seulement depuis juin 2024.
- **Décision :** Approximer
- **Raison :** Historique commun limité à 2024-2026.
- **Ce que la décision coûte :** Analyse sur 2 à 3 saisons ; une association ne prouve pas une causalité.
- **Termes du glossaire touchés :** aucun


## Décision 007 — [D3 : Haute-Garonne vs Occitanie vs France]

- **Date :** 18-11-2026
- **Auteurs :** Ange, Dorra
- **Question :** D3 — Comment se comporte la Météo des forêts en Haute-Garonne par rapport à l'Occitanie et au reste de la France ?
- **Manque :** Aucun manque bloquant.
- **Décision :** Collecter
- **Raison :** Météo des forêts suffit (96 départements).
- **Ce que la décision coûte :** Période courte (2024-2026) ; différences climatiques entre départements.
- **Termes du glossaire touchés :** aucun

## Décision 007 — [Proposition d'architecture]

- **Date :** 18-11-2026
- **Auteurs :** Ange
- **Question :** Aucune
- **Manque :** 
- **Décision :** A valider 
- **Raison :** 
- **Ce que la décision coûte :** Premier jet d'une architecture
- **Termes du glossaire touchés :** aucun


## Décision 008 — [KPI 4.1 : abandon provisoire]

- **Date :** 20-11-2026
- **Auteurs :** Ange, Mouad
- **Question :** Le KPI 4.1 (part des départs de feu éloignés d'un point d'appui) est-il calculable avec les données actuelles ?
- **Manque :** Aucune source de points d'appui retenue. Le carroyage DFCI couvre tout le territoire (mailles de 2 km) : la distance au centre de maille le plus proche reste inférieure à 1,35 km pour les 76 feux de Haute-Garonne (2016-2025), soit 0 % de feux éloignés à 5, 10 et 15 km.
- **Décision :** Abandonner le KPI 4.1 pour l'instant, après discussion avec Mouad, et laisser le temps de trouver les bonnes données (par exemple casernes ou centres de secours).
- **Raison :** Le proxy carroyage DFCI ne discrimine rien et ne permet aucune conclusion.
- **Ce que la décision coûte :** L'objectif 4 n'est pas couvert tant qu'une source de points d'appui n'est pas trouvée ; les vues `gold.kpi_4_1_*` (migration 0008) restent en base mais ne sont pas exploitées.
## Décision 009 — [Objectif 1 classé au rang 3]

- **Date :** 08-12-2026
- **Auteurs :** Ange
- **Question :** D1 — Dans quel ordre mener les objectifs ?
- **Manque :** Au plus 3 feux par commune de Haute-Garonne sur 2016-2025 : les rangs du KPI 1.1 sont presque ex æquo.
- **Décision :** Reporter (rang 3, après les objectifs 2 et 3).
- **Raison :** Classement peu robuste, bénéfice non chiffrable.
- **Ce que la décision coûte :** Les zones prioritaires sont présentées avec la réserve « écarts non significatifs ».
- **Termes du glossaire touchés :** aucun


## Décision 010 — [Objectif 3 : comparaison avec la France]

- **Date :** 08-12-2026
- **Auteurs :** Ange
- **Question :** D3 — Comment se comporte la Météo des forêts en Haute-Garonne par rapport à l'Occitanie et au reste de la France ?
- **Manque :** Seule l'Occitanie est chargée dans l'entrepôt.
- **Décision :** Renoncer à la comparaison avec la France.
- **Raison :** Chargement national non prioritaire, coût en volume (limite de 500 Mo).
- **Ce que la décision coûte :** Pas de lecture nationale ; la comparaison se limite à la Haute-Garonne et à l'Occitanie.
- **Termes du glossaire touchés :** aucun


## Décision 011 — [R2.4 : tableau de suivi des niveaux de danger]

- **Date :** 09-12-2026
- **Auteurs :** Ange, Mouad, Dorra
- **Question :** Quelle recommandation retenir pour répondre aux besoins du SDIS 31 et permettre un chiffrage opérationnel ?
- **Manque :** Les coûts réels des mobilisations et le seuil actuellement appliqué ne sont pas confirmés; les données météo locales couvrent peu d'événements.
- **Décision :** Retenir la mise en place d'un tableau de suivi des niveaux de danger, reliant les niveaux météo aux heures-agents, véhicules, coûts réels et interventions, puis comparant les seuils en simulation avant toute décision opérationnelle.
- **Raison :** Cette recommandation répond au besoin du SDIS 31 de mieux suivre et planifier la surveillance, et rend les mobilisations mesurables afin de construire un ROI prévisionnel à partir de données réelles.
- **Ce que la décision coûte :** Estimation combinée de R2.1 et R2.4 : 2 419–4 100 € de mise en place, puis 738–1 230 € par an. Les hypothèses de mobilisation et de coûts devront être validées par le SDIS 31 avant de présenter un ROI financier comme démontré.
- **Termes du glossaire touchés :** niveau de danger, heures-agents, jours-départements, ROI.