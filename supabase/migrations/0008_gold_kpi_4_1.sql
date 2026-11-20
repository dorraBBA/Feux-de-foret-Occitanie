-- 0008 : KPI 4.1 (proxy) : distance entre le centre de la commune du feu et le centre de la maille DFCI la plus proche
-- Limite : le carroyage DFCI couvre tout le territoire, la distance reste donc inférieure à 1,5 km (voir docs).

create or replace view gold.kpi_4_1_feux_detail as
select i.numero,
       i.annee,
       i.code_insee,
       c.nom,
       round((m.dist_m / 1000.0)::numeric, 2) as distance_km
from silver.incendie i
join silver.commune c using (code_insee)
cross join lateral (
    select st_distance(st_transform(c.centre, 2154), st_centroid(d.geom)) as dist_m
    from silver.carroyage_dfci d
    order by st_centroid(d.geom) <-> st_transform(c.centre, 2154)
    limit 1
) m
where i.code_dep = '31' and i.annee between 2016 and 2025;

create or replace view gold.kpi_4_1_part_eloignes as
select x.seuil_km,
       count(*) filter (where d.distance_km > x.seuil_km) as feux_eloignes,
       count(*)                                           as nb_feux,
       round(100.0 * count(*) filter (where d.distance_km > x.seuil_km) / count(*), 1) as part_pct
from gold.kpi_4_1_feux_detail d
cross join (values (5), (10), (15)) as x(seuil_km)
group by x.seuil_km;
