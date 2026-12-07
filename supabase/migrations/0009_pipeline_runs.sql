-- 0009 : suivi de la pipeline (migrations appliquées et journal des exécutions)

create table if not exists public.schema_migrations (
    version    text primary key,
    applied_at timestamptz not null default now()
);

create table if not exists bronze.pipeline_runs (
    id          bigint generated always as identity primary key,
    run_id      uuid        not null,
    step        text        not null,          -- migration, ingestion ou controle
    name        text        not null,
    status      text        not null check (status in ('ok', 'echec')),
    bronze_rows bigint,
    silver_rows bigint,
    detail      text,
    started_at  timestamptz not null default now(),
    duration_s  numeric
);
