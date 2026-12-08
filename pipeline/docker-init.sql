-- Reproduit l'environnement Supabase : PostGIS vit dans le schéma "extensions", présent dans le search_path
-- (l'image postgis l'installe par défaut dans public : on le retire, la migration 0001 le recrée au bon endroit)
drop extension if exists postgis_tiger_geocoder cascade;
drop extension if exists postgis_topology cascade;
drop extension if exists postgis cascade;
create schema if not exists extensions;
alter database entrepot set search_path = "$user", public, extensions;
