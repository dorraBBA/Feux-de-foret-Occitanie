"""Contrôles qualité exécutés à la fin de la pipeline. Chaque contrôle renvoie (nom, ok, détail)."""

# (nom, requête renvoyant un entier, minimum attendu)
MIN_ROWS = [
    ("silver.meteo_foret non vide", "select count(*) from silver.meteo_foret", 30000),
    ("silver.commune : 13 départements d'Occitanie", "select count(distinct code_dep) from silver.commune", 13),
    ("silver.commune : communes chargées", "select count(*) from silver.commune", 4400),
    ("silver.incendie : 2015 à 2025", "select count(*) from silver.incendie", 30000),
    ("silver.carroyage_dfci : mailles Occitanie", "select count(*) from silver.carroyage_dfci", 18000),
    ("silver.intervention_sdis non vide", "select count(*) from silver.intervention_sdis", 900),
    ("silver.foret_commune : communes couvertes", "select count(distinct code_insee) from silver.foret_commune", 4000),
    ("gold.kpi_2_1 : 4 niveaux de danger", "select count(*) from gold.kpi_2_1_taux_feux_par_niveau", 4),
    ("gold.kpi_3_1 : mois de saisonnalité", "select count(*) from gold.kpi_3_1_saisonnalite", 20),
    ("gold.kpi_1_1 : communes de Haute-Garonne", "select count(*) from gold.kpi_1_1_feux_par_commune", 580),
]

# (nom, requête renvoyant le nombre d'anomalies : doit valoir 0)
ANOMALIES = [
    ("silver.incendie : doublons (annee, numero)",
     "select count(*) from (select 1 from silver.incendie group by annee, numero having count(*) > 1) d"),
    ("silver.meteo_foret : doublons (date, département)",
     "select count(*) from (select 1 from silver.meteo_foret group by date_jour, code_dep having count(*) > 1) d"),
    ("silver.meteo_foret : niveaux hors 1 à 4",
     "select count(*) from silver.meteo_foret where niveau_j1 is not null and niveau_j1 not between 1 and 4"),
    ("silver.incendie : dates d'alerte vides", "select count(*) from silver.incendie where date_alerte is null"),
    ("gold.foret_commune : boisement hors 0-100 %",
     "select count(*) from gold.foret_commune where taux_boisement_pct not between 0 and 100"),
    ("gold.kpi_2_2 : parts hors 0-100 %",
     "select count(*) from gold.kpi_2_2_jours_surveillance where part_pct not between 0 and 100"),
]


def run_checks(cur):
    results = []
    for name, sql, minimum in MIN_ROWS:
        cur.execute(sql)
        n = cur.fetchone()[0]
        results.append((name, n >= minimum, f"{n} (minimum {minimum})"))
    for name, sql in ANOMALIES:
        cur.execute(sql)
        n = cur.fetchone()[0]
        results.append((name, n == 0, f"{n} anomalie(s)"))
    # le taux de feux doit croître avec le niveau de danger (cœur de la recommandation)
    cur.execute("select feux_par_jour_dep from gold.kpi_2_1_taux_feux_par_niveau order by niveau_danger")
    taux = [float(r[0]) for r in cur.fetchall()]
    results.append(("gold.kpi_2_1 : taux croissant avec le niveau", taux == sorted(taux), str(taux)))
    return results
