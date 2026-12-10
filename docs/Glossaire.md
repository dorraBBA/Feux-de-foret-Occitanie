# Glossaire — [Occitanie]

Dernière mise à jour : 2026-12-08


## Grain

**Définition :** Ce que représente une ligne dans un jeu de données

**Sources et colonnes :** Variables selon la source

**Divergences :** Le grain peut différer entre les sources

**Règle retenue :** Identifier systématiquement ce que représente une ligne

**Unité ou granularité :** Événement, commune, jour, année, etc

**Exemple :** Une ligne BDIFF = un incendie

**Statut :** validé

**Origine de la définition :** Glossaire Data ; https://www.getdbt.com/blog/guide-to-data-grain

**Ajouté par :** Ange-Samuel Brou, 2026-11-17


## Emprise

**Définition :** Étendue géographique couverte par un jeu de données.

**Sources et colonnes :** [CNIG - La donnée géolocalisée](https://cnig.gouv.fr/la-donnee-geolocalisee-r21398.html)

**Divergences :** L'emprise varie selon la source et son territoire couvert.

**Règle retenue :** Indiquer le territoire réellement couvert par les données et harmoniser les échelles (commune, département, région) entre les sources.

**Unité ou granularité :** Commune, département, région, France, etc.

**Exemple :** Emprise : région Occitanie.

**Statut :** proposé

**Origine de la définition :** CNIG — standards et métadonnées des données géographiques.

**Ajouté par :** Ange-Samuel Brou, 2026-11-17


## Guet

**Définition :** Surveillance d'un territoire permettant de détecter rapidement les départs de feu.

**Sources et colonnes :** [Ministère de l'Intérieur - Lutte contre les feux de forêt](https://www.interieur.gouv.fr/fr/Espace-presse/Dossiers-de-presse/Proteger-les-populations-les-biens-et-l-environnement-contre-les-feux-de-foret)

**Divergences :** Le guet peut être fixe, mobile ou assuré par différents moyens de surveillance.

**Règle retenue :** Surveillance destinée à détecter et signaler rapidement un départ de feu.

**Unité ou granularité :** Zone / dispositif de surveillance.

**Exemple :** Surveillance d'un massif forestier pendant la saison estivale.

**Statut :** proposé

**Origine de la définition :** Ministère de l'Intérieur — stratégie nationale de lutte contre les feux de forêt.

**Ajouté par :** Ange-Samuel Brou, 2026-11-17


## Fausse alerte

**Définition :** Journée-département de niveau de danger élevé sans départ de feu enregistré.

**Sources et colonnes :** Météo des forêts (`date`, `num_dep`, `niveau_j1`) et BDIFF (`Date de première alerte`, `Code INSEE`).

**Divergences :** La définition et les critères de mesure peuvent varier ; le seuil de « danger élevé » n'est pas publié par le SDIS 31.

**Règle retenue :** Journée-département dont `niveau_j1` est supérieur ou égal au seuil étudié (2, 3 ou 4) et sans incendie BDIFF le même jour dans le département. Mesurable avec `gold.jour_departement` (`nb_feux = 0`).

**Unité ou granularité :** Journée-département

**Exemple :** Danger élevé annoncé sans incendie enregistré

**Statut :** à vérifier

**Origine de la définition :** Analyse du besoin métier

**Ajouté par :** Dorra Boucharbia, 2026-11-17


## Départ de feu

**Définition :** Début d'un incendie dans un espace naturel ou forestier

**Sources et colonnes :** Base de données BDIFF

**Divergences :** Les types de feux pris en compte peuvent varier

**Règle retenue :** Un départ de feu = une ligne de la BDIFF (incendie de forêt ou de végétation déclaré, 2015 à 2025 dans notre entrepôt, clé `Année` + `Numéro`).

**Unité ou granularité :** Événement

**Exemple :** Une ligne BDIFF = un incendie

**Statut :** à vérifier

**Origine de la définition :** Données BDIFF

**Ajouté par :** Dorra Boucharbia, 2026-11-17


## Dispositif renforcé

**Définition :** Moyens supplémentaires de patrouille et de surveillance contre les incendies

**Sources et colonnes :** Données opérationnelles des services de secours

**Divergences :** Les moyens et les coûts peuvent varier selon les territoires

**Règle retenue :** Identifier les moyens mobilisés et leurs coûts

**Unité ou granularité :** Dispositif par zone et par période

**Exemple :** Déploiement de patrouilles supplémentaires en période de risque élevé

**Statut :** à vérifier

**Origine de la définition :** Analyse du besoin métier

**Ajouté par :** Dorra Boucharbia, 2026-11-17


## Seuil de déclenchement

**Définition :** Niveau de danger à partir duquel le dispositif de surveillance est renforcé

**Sources et colonnes :** Données Météo-France et données opérationnelles

**Divergences :** Le seuil peut varier selon les territoires

**Règle retenue :** Identifier le seuil actuellement utilisé

**Unité ou granularité :** Niveau de danger

**Exemple :** Le niveau de danger élevé déclenche des patrouilles supplémentaires

**Statut :** à vérifier

**Origine de la définition :** Analyse du besoin métier

**Ajouté par :** Dorra Boucharbia, 2026-11-17


## SDIS

**Définition** : Service Départemental d'Incendie et de Secours, chargé des opérations de secours et de la lutte contre les incendies.

**Sources et colonnes** : Données et statistiques des SDIS.

**Divergences** : Les moyens et les méthodes d'intervention peuvent varier selon les départements.

**Règle retenue** : Identifier le SDIS concerné et son département.

**Unité ou granularité** : Département.

**Exemple** : Le SDIS 31 intervient en Haute-Garonne.

**Statut** : validé

**Origine de la définition** : Services départementaux d'incendie et de secours.

**Ajouté par** : Mouad Arahal, 2026-11-17


## Météo des forêts

**Définition** : Indicateur de Météo-France qui informe sur le niveau de danger de feu de forêt.

**Sources et colonnes** : Météo-France, niveaux de danger par département et par jour.

**Divergences** : Le niveau de danger varie selon les conditions météorologiques et les territoires.

**Règle retenue** : Utiliser les niveaux officiels de Météo-France.

**Unité ou granularité** : Département et jour.

**Exemple** : Un département est classé en danger élevé.

**Statut** : validé

**Origine de la définition** : Météo-France.

**Ajouté par** : Mouad Arahal, 2026-11-17


## Patrouilles

**Définition** : Équipes qui se déplacent pour surveiller les zones à risque et détecter les départs de feu.

**Sources et colonnes** : Informations opérationnelles du SDIS sur les moyens de surveillance.

**Divergences** : La fréquence et les zones de patrouille peuvent varier selon le risque.

**Règle retenue** : Adapter les patrouilles aux zones et aux périodes les plus exposées.

**Unité ou granularité** : Patrouille, zone et période.

**Exemple** : Une équipe surveille une zone forestière pendant une journée à risque.

**Statut** : validé

**Origine de la définition** : Organisation de la surveillance des incendies.

**Ajouté par** : Mouad Arahal, 2026-11-17

## Niveau de danger (niveau_j1, niveau_j2)

**Définition :** Niveau de 1 à 4 de la Météo des forêts. `niveau_j1` est le niveau du jour, `niveau_j2` celui du lendemain.

**Sources et colonnes :** Météo des forêts : `niveau_j1`, `niveau_j2` (`silver.meteo_foret`).

**Divergences :** Les niveaux sont ceux de Météo-France, calculés par département.

**Règle retenue :** Utiliser `niveau_j1` dans tous les KPIs.

**Unité ou granularité :** Département et jour

**Exemple :** Le 5 juillet 2025, le département 31 est au niveau 2.

**Statut :** proposé

**Origine de la définition :** Météo-France.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Journée-département

**Définition :** Une observation correspondant à un couple (date, département) dans la Météo des forêts. C'est le dénominateur des taux des KPI 2.1 et 2.2.

**Sources et colonnes :** `gold.jour_departement` (`date_jour`, `code_dep`).

**Divergences :** Le nombre de départements observés peut varier selon les jours de saison.

**Règle retenue :** Compter une ligne par couple (date, département) ; période commune BDIFF et météo : 2024-06-03 au 2025-12-31.

**Unité ou granularité :** Département et jour

**Exemple :** Le 10 août, une observation pour la Haute-Garonne et une pour l'Aude comptent comme deux journées-départements, même si elles concernent la même date. Pour un seul département, chaque date observée compte une fois.

**À ne pas confondre :** Le nombre de journées-départements n'est pas le nombre de dates distinctes du calendrier ni le nombre réel de jours de mobilisation des équipes. Par exemple, si 13 départements sont observés le même jour, cela représente 13 journées-départements.

**Statut :** proposé

**Origine de la définition :** Définition du projet (KPI 2.1).

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Taux de départs de feu par niveau de danger

**Définition :** Nombre de départs de feu observés à un niveau de danger, divisé par le nombre de journées-départements de ce niveau.

**Sources et colonnes :** `gold.kpi_2_1_taux_feux_par_niveau`.

**Divergences :** Une association n'est pas une causalité ; le danger départemental remplace le danger local.

**Règle retenue :** Feux / journées-départements, en feux par journée-département.

**Unité ou granularité :** Niveau de danger

**Exemple :** Occitanie : 0,04 au niveau 1, 0,35 au niveau 2, 0,80 au niveau 3.

**Statut :** proposé

**Origine de la définition :** KPI 2.1 (`kpi/02_fiches_indicateurs.md`).

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Surveillance renforcée (journée au-dessus du seuil)

**Définition :** Journée-département dont le niveau de danger est supérieur ou égal au seuil retenu. C'est la journée où le dispositif renforcé serait déclenché.

**Sources et colonnes :** `gold.kpi_2_2_jours_surveillance`, `gold.kpi_3_2_jours_niveau_mois`.

**Divergences :** Le seuil réel du SDIS 31 n'est pas publié.

**Règle retenue :** Seuil étudié : 2, 3 ou 4.

**Unité ou granularité :** Journée-département

**Exemple :** Seuil 2 : 1 054 journées-départements sur 3 120 en Occitanie.

**Statut :** proposé

**Origine de la définition :** KPI 2.2 ; voir aussi « Dispositif renforcé » et « Seuil de déclenchement ».

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Saison de feux

**Définition :** Période couverte par la Météo des forêts, de fin mai ou juin à début octobre.

**Sources et colonnes :** Météo des forêts : plage de `date` de chaque fichier annuel.

**Divergences :** Les dates de début et de fin changent chaque année.

**Règle retenue :** Pas de donnée météo hors saison ; les taux ne portent que sur la saison.

**Unité ou granularité :** Jour

**Exemple :** 2024 : du 3 juin au 30 septembre.

**Statut :** proposé

**Origine de la définition :** Météo-France (fichiers `mdf_2024` à `mdf_2026`).

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Indice de saisonnalité

**Définition :** Part des départs de feu d'un mois dans le total de l'année, en %.

**Sources et colonnes :** `gold.kpi_3_1_saisonnalite` (BDIFF, `date_alerte`).

**Divergences :** Dépend de la période retenue (2020-2025) et du territoire.

**Règle retenue :** Feux du mois / feux de la période, par territoire.

**Unité ou granularité :** Mois

**Exemple :** Août : 23 % des feux en Occitanie, 34 % en Haute-Garonne.

**Statut :** proposé

**Origine de la définition :** KPI 3.1.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Taux de boisement

**Définition :** Surface forestière d'une commune divisée par sa surface totale, en %. Plafonné à 100 % (artefact de découpage).

**Sources et colonnes :** `gold.foret_commune`, `gold.kpi_1_2_boisement_commune`.

**Divergences :** Le millésime de la BD Forêt V2 est ancien et la définition de la forêt varie.

**Règle retenue :** Forêts et peupleraies comptées ; les landes sont comptées à part.

**Unité ou granularité :** Commune

**Exemple :** Taux de boisement de 36,7 % en moyenne sur 4 443 communes.

**Statut :** proposé

**Origine de la définition :** IGN, BD Forêt V2 ; KPI 1.2.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Commune exposée

**Définition :** Commune classée par son nombre moyen annuel de départs de feu sur 2016-2025.

**Sources et colonnes :** `gold.kpi_1_1_feux_par_commune`.

**Divergences :** Au plus 3 feux par commune de Haute-Garonne : les rangs sont presque ex æquo.

**Règle retenue :** Feux de 2016 à 2025 / 10 ; rang décroissant.

**Unité ou granularité :** Commune

**Exemple :** Melles et Fronton : 3 feux, soit 0,3 par an.

**Statut :** proposé

**Origine de la définition :** KPI 1.1.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Point d'appui

**Définition :** Lieu de secours ou de surveillance (caserne, poste, point de rencontre) servant à mesurer l'éloignement d'un feu.

**Sources et colonnes :** Aucune source retenue.

**Divergences :** Le carroyage DFCI ne convient pas comme proxy.

**Règle retenue :** Terme conservé, KPI 4.1 abandonné.

**Unité ou granularité :** Point

**Exemple :** Non applicable.

**Statut :** proposé

**Origine de la définition :** Décision 008 du journal.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Maille DFCI (carroyage DFCI)

**Définition :** Carré de 2 km de côté de la grille DFCI, référentiel de localisation utilisé pour la défense des forêts contre l'incendie.

**Sources et colonnes :** `silver.carroyage_dfci` (`maille`, `geom`, Lambert 93).

**Divergences :** Grille nationale ; seules les mailles d'Occitanie sont chargées (18 988).

**Règle retenue :** Une maille = un carré de 2 km.

**Unité ou granularité :** Maille

**Exemple :** Distance maximale d'un feu de Haute-Garonne à un centre de maille : 1,35 km.

**Statut :** proposé

**Origine de la définition :** DFCI, data.gouv.fr.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Proxy

**Définition :** Donnée de remplacement utilisée quand le champ voulu n'existe pas. Il se déclare avec son biais et le sens du biais.

**Sources et colonnes :** Rubrique 7 de chaque fiche d'indicateur.

**Divergences :** Un proxy peut surestimer ou sous-estimer.

**Règle retenue :** Écrire le proxy, son biais et son sens.

**Unité ou granularité :** Indicateur

**Exemple :** Danger départemental à la place du danger local exact.

**Statut :** proposé

**Origine de la définition :** Cours de définition de KPI.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Référence, bruit, seuil d'alerte

**Définition :** Référence : situation de comparaison choisie avant de regarder les résultats. Bruit : variation habituelle d'une année à l'autre. Seuil d'alerte : valeur placée au-delà de la plus forte variation observée, liée à une décision.

**Sources et colonnes :** Fiches d'indicateurs (S3).

**Divergences :** Le bruit n'est pas estimable si l'historique est trop court.

**Règle retenue :** Écrire « non estimable » avec la raison.

**Unité ou granularité :** Indicateur

**Exemple :** Météo : 2 saisons seulement, bruit à estimer avec prudence.

**Statut :** proposé

**Origine de la définition :** Cours de définition de KPI.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Baseline

**Définition :** Situation sans la recommandation. Seuls les coûts et bénéfices ajoutés par rapport à elle entrent dans le ROI.

**Sources et colonnes :** `kpi/06_roi.md`.

**Divergences :** Notre baseline (dispositif renforcé dès le niveau 2) est une hypothèse.

**Règle retenue :** Ne compter que ce que la recommandation ajoute.

**Unité ou granularité :** Recommandation

**Exemple :** Le jeu de données et la pipeline existent sans le projet : non comptés.

**Statut :** proposé

**Origine de la définition :** Cours de définition de KPI.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## ROI, horizon, délai de retour, hypothèse critique

**Définition :** ROI = (bénéfices − coûts) / coûts, sur un horizon écrit. Délai de retour : période où le cumul net devient positif. Hypothèse critique : paramètre à statut « hypothèse » dont la plus petite variation fait basculer la décision.

**Sources et colonnes :** `kpi/06_roi.md`.

**Divergences :** Un ROI sans horizon n'a pas de sens.

**Règle retenue :** Horizon de 3 ans ; statut de chaque chiffre : sourcé, estimé ou hypothèse.

**Unité ou granularité :** Recommandation

**Exemple :** ROI central de 161 % sur 3 ans ; hypothèse critique : coût d'un feu manqué.

**Statut :** proposé

**Origine de la définition :** Cours de définition de KPI, séance 4.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08


## Bronze, Silver, Gold

**Définition :** Couches de l'entrepôt : Bronze = données brutes jamais modifiées ; Silver = données nettoyées et typées ; Gold = vues SQL des KPIs lues par Power BI.

**Sources et colonnes :** Schémas `bronze`, `silver`, `gold` de PostgreSQL.

**Divergences :** Aucune.

**Règle retenue :** Une donnée ne passe d'une couche à l'autre que par la pipeline (`pipeline/run_all.py`).

**Unité ou granularité :** Table ou vue

**Exemple :** `bronze.raw_rows` puis `silver.incendie` puis `gold.kpi_1_1_feux_par_commune`.

**Statut :** proposé

**Origine de la définition :** `pipeline/README.md`.

**Ajouté par :** Ange-Samuel Brou, 2026-12-08
