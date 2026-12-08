"""Point d'entrée unique de la pipeline : migrations, ingestion (bronze + silver), gold, contrôles qualité.

Usage : python pipeline/run_all.py [--skip source ...] [--only source ...]
Base cible : DATABASE_URL (sinon SUPABASE_DB_URL, sinon le conteneur docker-compose.yml).
Relançable à volonté : on obtient toujours le même résultat (les vues gold ont des fenêtres de dates fixes).
"""
import argparse
import sys
import time
import uuid

import yaml

import load_bronze as lb
from checks import run_checks

MIGRATIONS = lb.HERE.parent / "supabase" / "migrations"


def log(cur, run_id, step, name, status, started, bronze=None, silver=None, detail=None):
    cur.execute(
        """insert into bronze.pipeline_runs (run_id, step, name, status, bronze_rows, silver_rows, detail, duration_s)
           values (%s, %s, %s, %s, %s, %s, %s, %s)""",
        (run_id, step, name, status, bronze, silver, detail, round(time.time() - started, 1)),
    )


def migrate(conn):
    """Applique les migrations pas encore appliquées, dans l'ordre. Renvoie la liste des versions appliquées."""
    done = set()
    with conn.cursor() as cur:
        cur.execute("select to_regclass('public.schema_migrations')")
        if cur.fetchone()[0]:
            cur.execute("select version from public.schema_migrations")
            done = {r[0] for r in cur.fetchall()}
    applied = []
    for path in sorted(MIGRATIONS.glob("*.sql")):
        if path.stem in done:
            continue
        with conn.cursor() as cur:
            cur.execute(path.read_text(encoding="utf-8"))
            if path.stem >= "0009":  # la table de suivi n'existe qu'à partir de la migration 0009
                cur.execute("insert into public.schema_migrations (version) values (%s) on conflict do nothing",
                            (path.stem,))
        conn.commit()
        applied.append(path.stem)
        print(f"migration {path.stem} appliquée")
    # les migrations antérieures à 0009 sont aussi marquées une fois la table créée
    with conn.cursor() as cur:
        cur.executemany("insert into public.schema_migrations (version) values (%s) on conflict do nothing",
                        [(p.stem,) for p in sorted(MIGRATIONS.glob("*.sql"))])
    conn.commit()
    return applied


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip", nargs="*", default=[], help="sources à ne pas charger")
    parser.add_argument("--only", nargs="*", default=[], help="ne charger que ces sources")
    args = parser.parse_args()

    run_id = uuid.uuid4()
    sources = yaml.safe_load((lb.HERE / "sources.yml").read_text(encoding="utf-8"))
    failed = False

    with lb.connect() as conn:
        print("== 1. Migrations")
        t = time.time()
        applied = migrate(conn)
        with conn.cursor() as cur:
            log(cur, run_id, "migration", "schema", "ok", t, detail=f"{len(applied)} migration(s) appliquée(s)")
        conn.commit()

        print("== 2. Ingestion (bronze) et nettoyage (silver)")
        for name, cfg in sources.items():
            if name in args.skip or (args.only and name not in args.only):
                continue
            if cfg.get("optional") and name not in args.only:
                continue
            t = time.time()
            try:
                with conn.cursor() as cur:
                    bronze, silver = lb.run_source(cur, name, cfg)
                    log(cur, run_id, "ingestion", name, "ok", t, bronze, silver)
                conn.commit()
            except Exception as exc:  # une source en échec n'arrête pas les autres
                conn.rollback()
                failed = True
                print(f"{name}: ECHEC ({exc})")
                with conn.cursor() as cur:
                    log(cur, run_id, "ingestion", name, "echec", t, detail=str(exc)[:500])
                conn.commit()

        print("== 3. Contrôles qualité (gold)")
        with conn.cursor() as cur:
            for check, ok, detail in run_checks(cur):
                print(f"{'OK    ' if ok else 'ECHEC '} {check} : {detail}")
                log(cur, run_id, "controle", check, "ok" if ok else "echec", time.time(), detail=detail)
                failed |= not ok
        conn.commit()

    print("\nPipeline terminée : " + ("ECHEC, voir ci-dessus" if failed else "tout est OK"))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
