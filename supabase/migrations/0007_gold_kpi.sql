-- 0007 : vues gold des KPIs 1.1 à 3.2 (le KPI 4.1 attend la source des points d'appui)
-- Fenêtre commune BDIFF x Météo des forêts : 2024-06-03 à 2025-12-31.

-- KPI 1.1 : départs de feu par commune de Haute-Garonne, 2016-2025 (10 ans)
create or replace view gold.kpi_1_1_feux_par_commune as
select c.code_insee,
       c.nom,
       count(i.numero)                                  as nb_feux,
       10                                               as nb_annees,
       round(count(i.numero) / 10.0, 2)                 as feux_par_an,
       rank() over (order by count(i.numero) desc)      as rang
from silver.commune c
left join silver.incendie i
       on i.code_insee = c.code_insee
      and i.annee between 2016 and 2025
where c.code_dep = '31'
group by c.code_insee, c.nom;

-- KPI 1.2 : part de la surface forestière par commune (13 départements)
create or replace view gold.kpi_1_2_boisement_commune as
select f.code_insee,
       f.nom,
       c.code_dep,
       round(f.surface_commune_m2 / 1e6, 2) as surface_commune_km2,
       round(f.surface_foret_m2 / 1e6, 2)   as surface_foret_km2,
       f.taux_boisement_pct
from gold.foret_commune f
join silver.commune c using (code_insee);

-- Croisement journalier : un jour-département = une ligne, avec le nombre de feux du jour
create or replace view gold.jour_departement as
select m.date_jour,
       m.code_dep,
       m.nom_dep,
       m.niveau_j1,
       count(i.numero) as nb_feux
from silver.meteo_foret m
left join silver.incendie i
       on i.date_alerte::date = m.date_jour
      and i.code_dep = m.code_dep
where m.date_jour between date '2024-06-03' and date '2025-12-31'
  and m.code_dep in (select distinct code_dep from silver.commune)
  and m.niveau_j1 is not null
group by m.date_jour, m.code_dep, m.nom_dep, m.niveau_j1;

-- KPI 2.1 : feux par journée-département selon le niveau de danger (Occitanie)
create or replace view gold.kpi_2_1_taux_feux_par_niveau as
select niveau_j1                                         as niveau_danger,
       count(*)                                          as jours_departements,
       sum(nb_feux)                                      as nb_feux,
       round(sum(nb_feux)::numeric / count(*), 4)        as feux_par_jour_dep
from gold.jour_departement
group by niveau_j1
order by niveau_j1;

-- KPI 2.2 : part des journées-départements au-dessus d'un seuil (2, 3 ou 4), par département
create or replace view gold.kpi_2_2_jours_surveillance as
select j.code_dep,
       j.nom_dep,
       s.seuil,
       count(*)                                                       as jours_observes,
       count(*) filter (where j.niveau_j1 >= s.seuil)                 as jours_au_dessus_seuil,
       round(100.0 * count(*) filter (where j.niveau_j1 >= s.seuil) / count(*), 1) as part_pct
from gold.jour_departement j
cross join (values (2), (3), (4)) as s(seuil)
group by j.code_dep, j.nom_dep, s.seuil;

-- KPI 3.1 : saisonnalité des départs de feu, 2020-2025 (part de chaque mois dans le total)
create or replace view gold.kpi_3_1_saisonnalite as
with feux as (
    select extract(month from date_alerte)::int as mois,
           (code_dep = '31')                    as haute_garonne
    from silver.incendie
    where annee between 2020 and 2025
)
select t.territoire,
       f.mois,
       count(*) as nb_feux,
       round(100.0 * count(*) / sum(count(*)) over (partition by t.territoire), 1) as part_pct
from feux f
join (values ('Occitanie', null::boolean), ('Haute-Garonne', true)) as t(territoire, hg)
  on t.hg is null or f.haute_garonne = t.hg
group by t.territoire, f.mois;

-- KPI 3.2 : part des jours d'un mois avec niveau_j1 >= N (N = 2, 3, 4), par département
create or replace view gold.kpi_3_2_jours_niveau_mois as
select j.code_dep,
       j.nom_dep,
       extract(month from j.date_jour)::int                                as mois,
       s.n                                                                 as niveau_min,
       count(*)                                                            as jours_observes,
       count(*) filter (where j.niveau_j1 >= s.n)                          as jours_au_dessus,
       round(100.0 * count(*) filter (where j.niveau_j1 >= s.n) / count(*), 1) as part_pct
from gold.jour_departement j
cross join (values (2), (3), (4)) as s(n)
group by j.code_dep, j.nom_dep, extract(month from j.date_jour), s.n;
