"""
SDIS Occitanie — Analyse et validation des recommandations KPI
===============================================================

Application Streamlit pour analyser :
1) le ciblage territorial des communes ;
2) les seuils météorologiques J+1 ;
3) les calendriers saisonniers.

Lancement :
    pip install -r requirements.txt
    streamlit run sdis_kpi_dashboard.py

Formats acceptés : CSV, XLSX, XLS.
Les colonnes sont sélectionnables dans l'interface. Les noms courants sont
détectés automatiquement, mais doivent toujours être vérifiés.

Important :
- Les résultats sont des indicateurs d'aide à la décision, pas des consignes
  opérationnelles.
- Le seuil météo est interprété comme une valeur numérique dans la colonne
  J+1 associée à la date du départ de feu.
- Pour l'objectif 3, le fichier BDIFF doit être limité à l'Occitanie, ou filtré
  avec les codes départementaux proposés dans l'interface.
"""

from __future__ import annotations

import io
import re
import unicodedata
from dataclasses import dataclass
from typing import Optional

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ---------------------------------------------------------------------------
# Configuration générale
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="SDIS Occitanie | Validation KPI",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded",
)

TARGETS = {
    "kpi_1_fire": 50.0,
    "kpi_1_forest": 30.0,
    "kpi_2_capture": 80.0,
    "kpi_2_load": 40.0,
    "kpi_3_fire": 80.0,
    "kpi_3_weather": 90.0,
}

OCCITANIE_CODES = {
    "09", "11", "12", "30", "31", "32", "34",
    "46", "48", "65", "66", "81", "82"
}

MONTHS_FR = {
    1: "Janvier", 2: "Février", 3: "Mars", 4: "Avril",
    5: "Mai", 6: "Juin", 7: "Juillet", 8: "Août",
    9: "Septembre", 10: "Octobre", 11: "Novembre", 12: "Décembre",
}

ALIASES = {
    "date": ["date", "date_incendie", "date_debut", "date du feu", "jour"],
    "commune": ["commune", "nom_commune", "libelle_commune", "libellé commune"],
    "department": ["departement", "département", "dep", "code_departement",
                   "code département", "code_dep", "nom_departement"],
    "danger": ["j+1", "j1", "niveau_j1", "niveau danger j+1",
               "niveau_de_danger", "danger", "indice", "niveau"],
    "forest_area": ["surface_forestiere", "surface forestière",
                    "surface_foret", "surface forêt", "surf_foret",
                    "surface_ha", "surface_ha_foret", "foret_ha"],
}


# ---------------------------------------------------------------------------
# Fonctions utilitaires
# ---------------------------------------------------------------------------

def clean_name(value: object) -> str:
    """Normalise un nom de colonne ou une commune."""
    text = str(value).strip().lower()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"[^a-z0-9+]+", "_", text)
    return text.strip("_")


def normalize_commune(value: object) -> str:
    if pd.isna(value):
        return ""
    text = str(value).strip().upper()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"^(COMMUNE DE|COMMUNE D[' ]|VILLE DE|LE|LA|LES)\s+", "", text)
    text = re.sub(r"[^A-Z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def normalize_department(value: object) -> str:
    """Retourne un code département sur deux caractères si possible."""
    if pd.isna(value):
        return ""
    raw = str(value).strip().upper()
    raw = raw.replace("DÉPARTEMENT", "").replace("DEPARTEMENT", "").strip()
    if raw in {"2A", "2B"}:
        return raw
    digits = re.sub(r"\D", "", raw)
    if digits:
        return digits.zfill(2) if len(digits) <= 2 else digits
    return clean_name(raw)


def guess_column(columns, key: str) -> Optional[str]:
    normalized = {col: clean_name(col) for col in columns}
    aliases = {clean_name(a) for a in ALIASES.get(key, [])}
    for original, normalized_name in normalized.items():
        if normalized_name in aliases:
            return original
    for original, normalized_name in normalized.items():
        if any(alias and alias in normalized_name for alias in aliases):
            return original
    return None


def read_uploaded_file(uploaded_file) -> pd.DataFrame:
    if uploaded_file is None:
        return pd.DataFrame()
    name = uploaded_file.name.lower()
    if name.endswith(".csv"):
        try:
            return pd.read_csv(uploaded_file, sep=None, engine="python")
        except UnicodeDecodeError:
            uploaded_file.seek(0)
            return pd.read_csv(uploaded_file, sep=None, engine="python", encoding="latin-1")
    if name.endswith((".xlsx", ".xls")):
        return pd.read_excel(uploaded_file)
    raise ValueError("Format non pris en charge. Utilisez CSV ou Excel.")


def choose_column(label: str, df: pd.DataFrame, key: str,
                  required: bool = True, help_text: str = "") -> Optional[str]:
    if df.empty:
        return None
    cols = list(df.columns)
    guessed = guess_column(cols, key)
    options = ["— Non renseigné —"] + cols
    default_index = options.index(guessed) if guessed in cols else 0
    selected = st.selectbox(
        label, options, index=default_index, key=f"map_{key}_{label}",
        help=help_text,
    )
    if selected == "— Non renseigné —":
        if required:
            st.warning(f"Veuillez sélectionner la colonne : {label}.")
        return None
    return selected


def parse_dates(series: pd.Series) -> pd.Series:
    return pd.to_datetime(series, errors="coerce", dayfirst=True)


def safe_percent(numerator: float, denominator: float) -> float:
    return float(numerator / denominator * 100) if denominator else np.nan


def status_label(value: float, target: float, higher_is_better: bool = True) -> str:
    if pd.isna(value):
        return "Non calculable"
    ok = value >= target if higher_is_better else value <= target
    return "Cible atteinte" if ok else "Cible non atteinte"


def metric_card(label: str, value: str, help_text: str = ""):
    st.metric(label, value, help=help_text or None)


def style_status(value):
    if value == "Cible atteinte":
        return "background-color: #d8f3dc; color: #14532d;"
    if value == "Cible non atteinte":
        return "background-color: #fee2e2; color: #991b1b;"
    return "background-color: #f3f4f6; color: #374151;"


@dataclass
class FireColumns:
    date: str
    commune: Optional[str]
    department: Optional[str]


# ---------------------------------------------------------------------------
# En-tête et chargement des données
# ---------------------------------------------------------------------------

st.title("🔥 SDIS Occitanie — Tableau de bord de validation des KPI")
st.caption(
    "Analyse reproductible des recommandations R1, R2 et R3 · "
    "BDIFF · Météo des forêts · BD Forêt V2"
)

with st.expander("Périmètre méthodologique et précautions", expanded=False):
    st.markdown(
        """
        **Objectif 1** : scénarios de 10, 15 et 20 communes, avec couverture
        des départs de feu et de la surface forestière départementale.

        **Objectif 2** : comparaison des seuils J+1 ≥ 2, ≥ 3 et ≥ 4.
        Le taux de captation est calculé uniquement sur les départs de feu
        associés à une ligne météo exploitable. La charge est calculée sur
        l'ensemble des journées-départements présentes dans le fichier météo.

        **Objectif 3** : scénarios de 3, 4, 6 et 7 mois, sélectionnés selon le
        nombre de départs de feu. La couverture météo est calculée sur les
        journées-départements à danger élevé (J+1 ≥ 3) présentes dans les
        archives disponibles.

        Les résultats dépendent du périmètre et de la qualité des fichiers
        chargés. Une donnée absente n'est jamais assimilée à un risque nul.
        """
    )

with st.sidebar:
    st.header("1 · Charger les données")
    fire_file = st.file_uploader(
        "BDIFF — départs de feu", type=["csv", "xlsx", "xls"],
        help="Un enregistrement par départ de feu, avec date et commune/département.",
    )
    weather_file = st.file_uploader(
        "Météo des forêts — archives", type=["csv", "xlsx", "xls"],
        help="Une ligne par journée-département, avec date, département et niveau J+1.",
    )
    forest_file = st.file_uploader(
        "BD Forêt V2 — surfaces par commune", type=["csv", "xlsx", "xls"],
        help="Surface forestière en hectares par commune, idéalement pour le département étudié.",
    )
    st.divider()
    st.header("2 · Paramètres")
    department_target = st.text_input(
        "Département pour l'objectif 1",
        value="31",
        help="Code département conseillé : 31 pour la Haute-Garonne.",
    )
    fire_start = st.date_input("Début de période BDIFF", value=pd.Timestamp("2016-01-01"))
    fire_end = st.date_input("Fin de période BDIFF", value=pd.Timestamp("2025-12-31"))
    obj3_start = st.date_input("Début période saisonnière", value=pd.Timestamp("2020-01-01"))
    obj3_end = st.date_input("Fin période saisonnière", value=pd.Timestamp("2025-12-31"))
    occ_codes_text = st.text_input(
        "Codes départements Occitanie (objectif 3)",
        value=", ".join(sorted(OCCITANIE_CODES)),
        help="Laissez les 13 codes si le fichier BDIFF contient plusieurs régions.",
    )
    strict_top_n = st.checkbox(
        "Scénarios territoriaux strictement limités à N communes",
        value=True,
        help="En cas d'égalité à la limite, le classement alphabétique départage les communes.",
    )

if not fire_file:
    st.info("Charge le fichier BDIFF dans le panneau latéral pour commencer.")
    st.markdown(
        """
        **Structure minimale attendue**
        - BDIFF : date du départ de feu, commune, département.
        - Météo : date, département, niveau de danger J+1.
        - BD Forêt V2 : commune, surface forestière en hectares.

        Tu peux charger les fichiers même si leurs noms de colonnes diffèrent :
        le mapping est configurable juste après l'import.
        """
    )
    st.stop()

try:
    fire_raw = read_uploaded_file(fire_file)
    weather_raw = read_uploaded_file(weather_file) if weather_file else pd.DataFrame()
    forest_raw = read_uploaded_file(forest_file) if forest_file else pd.DataFrame()
except Exception as exc:
    st.error(f"Erreur de lecture d'un fichier : {exc}")
    st.stop()

# ---------------------------------------------------------------------------
# Mapping des colonnes
# ---------------------------------------------------------------------------

st.header("Configuration des colonnes")
st.caption("Vérifie les associations proposées automatiquement avant de lancer les calculs.")

with st.expander("A · Colonnes BDIFF", expanded=True):
    c1, c2, c3 = st.columns(3)
    with c1:
        fire_date_col = choose_column("Date du départ de feu", fire_raw, "date")
    with c2:
        fire_commune_col = choose_column("Commune BDIFF", fire_raw, "commune", required=False)
    with c3:
        fire_department_col = choose_column("Département BDIFF", fire_raw, "department", required=False)

with st.expander("B · Colonnes Météo des forêts", expanded=bool(weather_file)):
    if weather_raw.empty:
        st.info("Fichier météo non chargé : les objectifs 2 et 3 ne seront pas calculés.")
        weather_date_col = weather_department_col = danger_col = None
    else:
        w1, w2, w3 = st.columns(3)
        with w1:
            weather_date_col = choose_column("Date météo", weather_raw, "date")
        with w2:
            weather_department_col = choose_column("Département météo", weather_raw, "department")
        with w3:
            danger_col = choose_column(
                "Niveau de danger J+1", weather_raw, "danger",
                help_text="Colonne numérique contenant le niveau J+1 (ex. 1, 2, 3, 4).",
            )

with st.expander("C · Colonnes BD Forêt V2", expanded=bool(forest_file)):
    if forest_raw.empty:
        st.info("Fichier forêt non chargé : la couverture forestière de l'objectif 1 ne sera pas calculée.")
        forest_commune_col = forest_area_col = None
    else:
        f1, f2 = st.columns(2)
        with f1:
            forest_commune_col = choose_column("Commune BD Forêt", forest_raw, "commune")
        with f2:
            forest_area_col = choose_column("Surface forestière (ha)", forest_raw, "forest_area")

if not fire_date_col:
    st.error("La colonne de date BDIFF est obligatoire.")
    st.stop()

# ---------------------------------------------------------------------------
# Préparation et contrôle qualité
# ---------------------------------------------------------------------------

fire = fire_raw.copy()
fire["_date"] = parse_dates(fire[fire_date_col])
fire["_commune"] = (
    fire[fire_commune_col].map(normalize_commune)
    if fire_commune_col else ""
)
fire["_dep"] = (
    fire[fire_department_col].map(normalize_department)
    if fire_department_col else ""
)
fire = fire.dropna(subset=["_date"]).copy()

quality_rows = [
    ("Lignes BDIFF importées", len(fire_raw)),
    ("Lignes BDIFF avec date exploitable", len(fire)),
    ("Dates BDIFF manquantes / invalides", int(fire_raw[fire_date_col].isna().sum())
     + int(parse_dates(fire_raw[fire_date_col]).isna().sum()) - int(fire_raw[fire_date_col].isna().sum())),
    ("Communes BDIFF renseignées", int((fire["_commune"] != "").sum()) if fire_commune_col else 0),
    ("Départements BDIFF renseignés", int((fire["_dep"] != "").sum()) if fire_department_col else 0),
]

weather = pd.DataFrame()
weather_duplicates = 0
if not weather_raw.empty and weather_date_col and weather_department_col and danger_col:
    weather = weather_raw.copy()
    weather["_date"] = parse_dates(weather[weather_date_col])
    weather["_dep"] = weather[weather_department_col].map(normalize_department)
    weather["_danger"] = pd.to_numeric(
        weather[danger_col].astype(str).str.replace(",", ".", regex=False),
        errors="coerce",
    )
    weather = weather.dropna(subset=["_date", "_danger"]).copy()
    weather_duplicates = int(weather.duplicated(["_date", "_dep"]).sum())
    # Une seule ligne par département et par date : on conserve le niveau maximal.
    weather = (
        weather.groupby(["_date", "_dep"], as_index=False)
        .agg(_danger=("_danger", "max"))
    )
    quality_rows += [
        ("Lignes météo exploitables après dédoublonnage", len(weather)),
        ("Doublons météo date-département détectés", weather_duplicates),
        ("Lignes météo avec danger non numérique", int(pd.to_numeric(
            weather_raw[danger_col].astype(str).str.replace(",", ".", regex=False),
            errors="coerce",
        ).isna().sum())),
    ]

forest = pd.DataFrame()
if not forest_raw.empty and forest_commune_col and forest_area_col:
    forest = forest_raw.copy()
    forest["_commune"] = forest[forest_commune_col].map(normalize_commune)
    forest["_forest_ha"] = pd.to_numeric(
        forest[forest_area_col].astype(str).str.replace(",", ".", regex=False),
        errors="coerce",
    )
    forest = forest.dropna(subset=["_forest_ha"])
    forest = forest[forest["_forest_ha"] >= 0]
    forest = forest.groupby("_commune", as_index=False)["_forest_ha"].sum()

with st.expander("Contrôle qualité des données", expanded=False):
    st.dataframe(
        pd.DataFrame(quality_rows, columns=["Contrôle", "Résultat"]),
        use_container_width=True,
        hide_index=True,
    )
    if weather_duplicates:
        st.warning(
            f"{weather_duplicates} doublon(s) météo date-département détecté(s). "
            "Pour éviter de compter plusieurs fois une même journée, le niveau "
            "J+1 maximal a été conservé."
        )
    if not fire_department_col:
        st.warning("Pas de colonne département BDIFF : les filtres départementaux ne peuvent pas être appliqués.")
    if not fire_commune_col:
        st.warning("Pas de colonne commune BDIFF : l'objectif 1 ne peut pas être calculé.")

# ---------------------------------------------------------------------------
# Préparer les trois périmètres d'analyse
# ---------------------------------------------------------------------------

dept_code = normalize_department(department_target)
fire_obj1 = fire.copy()
if fire_department_col:
    fire_obj1 = fire_obj1[fire_obj1["_dep"] == dept_code]
fire_obj1 = fire_obj1[
    (fire_obj1["_date"] >= pd.Timestamp(fire_start))
    & (fire_obj1["_date"] <= pd.Timestamp(fire_end))
]

fire_obj3 = fire[
    (fire["_date"] >= pd.Timestamp(obj3_start))
    & (fire["_date"] <= pd.Timestamp(obj3_end))
].copy()

occ_codes = {
    normalize_department(x)
    for x in re.split(r"[,;\s]+", occ_codes_text.strip()) if x.strip()
}
if fire_department_col and occ_codes:
    fire_obj3 = fire_obj3[fire_obj3["_dep"].isin(occ_codes)]

# ---------------------------------------------------------------------------
# Navigation
# ---------------------------------------------------------------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "🎯 Objectif 1 · Territoires",
    "🌦️ Objectif 2 · Seuil météo",
    "📅 Objectif 3 · Saisonnalité",
    "📋 Synthèse & exports",
])

results = {}
exports = {}


# ===========================================================================
# OBJECTIF 1 — CIBLAGE TERRITORIAL
# ===========================================================================

with tab1:
    st.subheader("Objectif 1 — Ciblage territorial")
    st.write(
        f"Périmètre : département **{dept_code}** · "
        f"{fire_start.strftime('%d/%m/%Y')} au {fire_end.strftime('%d/%m/%Y')}."
    )

    if not fire_commune_col or fire_obj1.empty:
        st.warning("Données insuffisantes : vérifie la colonne commune, le département et la période.")
    else:
        commune_counts = (
            fire_obj1[fire_obj1["_commune"] != ""]
            .groupby("_commune")
            .size()
            .rename("departures")
            .reset_index()
        )
        commune_counts = commune_counts.sort_values(
            ["departures", "_commune"], ascending=[False, True]
        ).reset_index(drop=True)

        total_fires = len(fire_obj1)
        if not forest.empty:
            commune_stats = commune_counts.merge(forest, on="_commune", how="left")
            commune_stats["_forest_ha"] = commune_stats["_forest_ha"].fillna(0)
            total_forest = float(forest["_forest_ha"].sum())
        else:
            commune_stats = commune_counts.copy()
            commune_stats["_forest_ha"] = np.nan
            total_forest = np.nan

        scenario_rows = []
        selected_by_scenario = {}
        for n in [10, 15, 20]:
            selected = commune_stats.head(n).copy()
            if not strict_top_n and len(selected):
                cutoff = selected["departures"].min()
                selected = commune_stats[commune_stats["departures"] >= cutoff].copy()
            covered_fires = int(selected["departures"].sum())
            fire_coverage = safe_percent(covered_fires, total_fires)
            forest_coverage = (
                safe_percent(selected["_forest_ha"].sum(), total_forest)
                if not pd.isna(total_forest) and total_forest > 0 else np.nan
            )
            scenario_rows.append({
                "Scénario": f"{n} communes",
                "Nombre de communes": len(selected),
                "Départs de feu couverts": covered_fires,
                "Total départs de feu": total_fires,
                "Couverture des départs (%)": fire_coverage,
                "Surface forestière couverte (ha)": selected["_forest_ha"].sum()
                    if not pd.isna(total_forest) else np.nan,
                "Surface forestière totale (ha)": total_forest,
                "Couverture forestière (%)": forest_coverage,
                "KPI 1.1 ≥ 50 %": status_label(fire_coverage, TARGETS["kpi_1_fire"]),
                "KPI 1.2 ≥ 30 %": status_label(forest_coverage, TARGETS["kpi_1_forest"]),
            })
            selected_by_scenario[n] = selected
        scenario_df = pd.DataFrame(scenario_rows)
        results["objectif_1_scenarios"] = scenario_df
        exports["objectif_1_scenarios"] = scenario_df

        k1, k2, k3 = st.columns(3)
        metric_card("Départs de feu dans le périmètre", f"{total_fires:,}".replace(",", " "))
        metric_card("Communes avec au moins un départ", f"{len(commune_counts):,}".replace(",", " "))
        metric_card("Surface forestière départementale", f"{total_forest:,.1f} ha".replace(",", " ")
                    if not pd.isna(total_forest) else "Non disponible")

        st.markdown("#### Comparaison des scénarios territoriaux")
        st.dataframe(
            scenario_df.style.format({
                "Couverture des départs (%)": "{:.2f}%",
                "Couverture forestière (%)": "{:.2f}%",
                "Surface forestière couverte (ha)": "{:,.1f}",
                "Surface forestière totale (ha)": "{:,.1f}",
            }, na_rep="N/D").map(style_status, subset=["KPI 1.1 ≥ 50 %", "KPI 1.2 ≥ 30 %"]),
            use_container_width=True,
            hide_index=True,
        )

        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=scenario_df["Scénario"], y=scenario_df["Couverture des départs (%)"],
            name="Couverture des départs de feu",
        ))
        fig.add_hline(y=50, line_dash="dash", annotation_text="Cible KPI 1.1 : 50 %")
        fig.update_layout(
            title="Couverture historique des départs de feu",
            yaxis_title="Couverture (%)", xaxis_title="Scénario",
            yaxis_range=[0, 100],
        )
        st.plotly_chart(fig, use_container_width=True)

        if not forest.empty:
            fig_forest = px.bar(
                scenario_df, x="Scénario", y="Couverture forestière (%)",
                title="Couverture des surfaces forestières",
                text_auto=".1f",
            )
            fig_forest.add_hline(y=30, line_dash="dash", annotation_text="Cible KPI 1.2 : 30 %")
            fig_forest.update_yaxes(title="Couverture (%)", range=[0, 100])
            st.plotly_chart(fig_forest, use_container_width=True)
        else:
            st.info("Charge la BD Forêt V2 pour calculer le KPI de couverture forestière.")

        left, right = st.columns([1.2, 1])
        with left:
            st.markdown("#### Classement des communes")
            display_communes = commune_stats.copy()
            display_communes.insert(0, "Rang", np.arange(1, len(display_communes) + 1))
            display_communes = display_communes.rename(columns={
                "_commune": "Commune",
                "departures": "Départs de feu",
                "_forest_ha": "Surface forestière (ha)",
            })
            st.dataframe(
                display_communes[["Rang", "Commune", "Départs de feu", "Surface forestière (ha)"]]
                .style.format({"Surface forestière (ha)": "{:,.1f}"}, na_rep="N/D"),
                use_container_width=True, hide_index=True, height=420,
            )
        with right:
            st.markdown("#### Répartition des départs")
            top_chart = commune_counts.head(15).sort_values("departures")
            fig_top = px.bar(
                top_chart, x="departures", y="_commune", orientation="h",
                title="15 communes les plus concernées",
                labels={"departures": "Départs de feu", "_commune": "Commune"},
            )
            st.plotly_chart(fig_top, use_container_width=True)

        # Égalités à la limite du top N
        tie_notes = []
        for n in [10, 15, 20]:
            if len(commune_counts) >= n:
                cutoff = commune_counts.iloc[n - 1]["departures"]
                tied = int((commune_counts["departures"] == cutoff).sum())
                if tied > 1:
                    tie_notes.append(f"Top {n} : {tied} communes ont {cutoff} départ(s), ex æquo au seuil.")
        if tie_notes:
            st.warning("Égalités détectées : " + " · ".join(tie_notes)
                       + " Le classement strict utilise l'ordre alphabétique pour départager.")
        st.caption(
            "Attention : ce classement historique ne suffit pas à définir des circuits "
            "de patrouille. Accessibilité, localisation précise, moyens et expertise SDIS "
            "restent nécessaires."
        )


# ===========================================================================
# OBJECTIF 2 — SEUIL MÉTÉOROLOGIQUE
# ===========================================================================

with tab2:
    st.subheader("Objectif 2 — Seuil de déclenchement météorologique")
    if weather.empty or not fire_department_col:
        st.warning("Charge les archives météo et vérifie les colonnes département/date BDIFF et météo.")
    else:
        period_fires = fire[
            (fire["_date"] >= pd.Timestamp("2024-01-01"))
            & (fire["_date"] <= pd.Timestamp("2025-12-31"))
        ].copy()

        # Jointure sur date + département. Les départs non associés restent
        # comptabilisés dans le diagnostic de complétude, mais pas dans le taux
        # de captation, conformément au périmètre exploitable défini.
        fire_weather = period_fires.merge(
            weather, left_on=["_date", "_dep"], right_on=["_date", "_dep"],
            how="left", indicator=True,
        )
        matched = fire_weather[fire_weather["_merge"] == "both"].copy()
        unmatched_count = int((fire_weather["_merge"] == "left_only").sum())
        matched_fire_count = len(matched)
        total_fire_period = len(period_fires)

        # Le taux de charge est calculé sur le même intervalle 2024–2025
        # que celui utilisé pour évaluer la captation des départs de feu.
        weather_obj2 = weather[
            (weather["_date"] >= pd.Timestamp("2024-01-01"))
            & (weather["_date"] <= pd.Timestamp("2025-12-31"))
        ].copy()

        thresholds = []
        for threshold in [2, 3, 4]:
            captured = int((matched["_danger"] >= threshold).sum())
            capture_rate = safe_percent(captured, matched_fire_count)
            load_rate = safe_percent(
                (weather_obj2["_danger"] >= threshold).sum(), len(weather_obj2)
            )
            thresholds.append({
                "Seuil J+1": f"≥ {threshold}",
                "Départs captés": captured,
                "Départs météo exploitables": matched_fire_count,
                "Taux de captation (%)": capture_rate,
                "Journées-départements au-dessus du seuil": int((weather_obj2["_danger"] >= threshold).sum()),
                "Total journées-départements météo": len(weather_obj2),
                "Charge prévisionnelle (%)": load_rate,
                "KPI 2.1 ≥ 80 %": status_label(capture_rate, TARGETS["kpi_2_capture"]),
                "KPI 2.2 ≤ 40 %": status_label(load_rate, TARGETS["kpi_2_load"], higher_is_better=False),
            })
        threshold_df = pd.DataFrame(thresholds)
        results["objectif_2_seuils"] = threshold_df
        exports["objectif_2_seuils"] = threshold_df

        a, b, c, d = st.columns(4)
        metric_card("Départs BDIFF 2024–2025", f"{total_fire_period:,}".replace(",", " "))
        metric_card("Départs avec météo exploitable", f"{matched_fire_count:,}".replace(",", " "))
        metric_card("Sans correspondance météo", f"{unmatched_count:,}".replace(",", " "))
        metric_card("Taux de correspondance", f"{safe_percent(matched_fire_count, total_fire_period):.2f}%"
                    if total_fire_period else "N/D")

        st.markdown("#### Comparaison des seuils")
        st.dataframe(
            threshold_df.style.format({
                "Taux de captation (%)": "{:.2f}%",
                "Charge prévisionnelle (%)": "{:.2f}%",
            }, na_rep="N/D").map(
                style_status, subset=["KPI 2.1 ≥ 80 %", "KPI 2.2 ≤ 40 %"]
            ),
            use_container_width=True, hide_index=True,
        )

        fig_threshold = go.Figure()
        fig_threshold.add_trace(go.Bar(
            x=threshold_df["Seuil J+1"], y=threshold_df["Taux de captation (%)"],
            name="Captation des départs de feu",
        ))
        fig_threshold.add_trace(go.Scatter(
            x=threshold_df["Seuil J+1"], y=threshold_df["Charge prévisionnelle (%)"],
            name="Charge prévisionnelle", mode="lines+markers",
        ))
        fig_threshold.add_hline(y=80, line_dash="dash", annotation_text="Cible captation : 80 %")
        fig_threshold.add_hline(y=40, line_dash="dot", annotation_text="Cible charge : 40 %")
        fig_threshold.update_layout(
            title="Compromis entre captation et charge prévisionnelle",
            yaxis_title="Pourcentage (%)", barmode="group",
        )
        st.plotly_chart(fig_threshold, use_container_width=True)

        both_targets = threshold_df[
            (threshold_df["KPI 2.1 ≥ 80 %"] == "Cible atteinte")
            & (threshold_df["KPI 2.2 ≤ 40 %"] == "Cible atteinte")
        ]
        if not both_targets.empty:
            st.success("Au moins un seuil atteint simultanément les deux cibles SMART.")
        else:
            st.warning(
                "Aucun seuil ne respecte simultanément les deux cibles SMART. "
                "Présente le compromis captation/charge au SDIS plutôt que de forcer un choix."
            )

        st.markdown("#### Distribution des niveaux J+1")
        danger_counts = weather_obj2["_danger"].value_counts().sort_index().rename_axis("Niveau J+1").reset_index(name="Journées-départements")
        fig_dist = px.bar(
            danger_counts, x="Niveau J+1", y="Journées-départements",
            title="Répartition des journées-départements par niveau de danger",
        )
        st.plotly_chart(fig_dist, use_container_width=True)

        st.caption(
            f"Le taux de captation est calculé sur {matched_fire_count} départs associés "
            f"à une météo exploitable. Les {unmatched_count} départs sans correspondance "
            "ne sont pas assimilés à des journées sans danger. La charge est un indicateur "
            "prévisionnel en journées-départements, pas un nombre d'agents mobilisés."
        )
        exports["objectif_2_diagnostic"] = pd.DataFrame([{
            "Départs BDIFF période": total_fire_period,
            "Départs météo exploitables": matched_fire_count,
            "Départs sans correspondance": unmatched_count,
            "Taux de correspondance (%)": safe_percent(matched_fire_count, total_fire_period),
        }])


# ===========================================================================
# OBJECTIF 3 — PLANIFICATION SAISONNIÈRE
# ===========================================================================

with tab3:
    st.subheader("Objectif 3 — Planification saisonnière")
    st.write(
        f"Périmètre BDIFF : {obj3_start.strftime('%d/%m/%Y')} au "
        f"{obj3_end.strftime('%d/%m/%Y')} · départements configurés : "
        f"{', '.join(sorted(occ_codes)) if occ_codes else 'tous'}."
    )

    if fire_obj3.empty:
        st.warning("Aucun départ de feu dans le périmètre saisonnier. Vérifie les dates et les départements.")
    else:
        fire_obj3 = fire_obj3.copy()
        fire_obj3["_month"] = fire_obj3["_date"].dt.month
        monthly = (
            fire_obj3.groupby("_month").size()
            .reindex(range(1, 13), fill_value=0)
            .rename("Départs de feu")
            .reset_index()
        )
        monthly["Mois"] = monthly["_month"].map(MONTHS_FR)
        total_season_fires = int(monthly["Départs de feu"].sum())
        monthly["Part des départs (%)"] = monthly["Départs de feu"].apply(
            lambda x: safe_percent(x, total_season_fires)
        )
        monthly = monthly.sort_values(
            ["Départs de feu", "_month"], ascending=[False, True]
        ).reset_index(drop=True)

        season_rows = []
        selected_months = {}
        for n in [3, 4, 6, 7]:
            chosen = sorted(monthly.head(n)["_month"].tolist())
            selected_months[n] = chosen
            covered = int(monthly[monthly["_month"].isin(chosen)]["Départs de feu"].sum())
            fire_cover = safe_percent(covered, total_season_fires)

            weather_cover = np.nan
            high_danger_total = 0
            high_danger_covered = 0
            if not weather.empty:
                weather_obj3 = weather[
                    (weather["_date"] >= pd.Timestamp(obj3_start))
                    & (weather["_date"] <= pd.Timestamp(obj3_end))
                ].copy()
                if occ_codes:
                    weather_obj3 = weather_obj3[weather_obj3["_dep"].isin(occ_codes)]
                weather_obj3["_month"] = weather_obj3["_date"].dt.month
                high_danger = weather_obj3[weather_obj3["_danger"] >= 3]
                high_danger_total = len(high_danger)
                high_danger_covered = int(high_danger["_month"].isin(chosen).sum())
                weather_cover = safe_percent(high_danger_covered, high_danger_total)

            season_rows.append({
                "Scénario": f"{n} mois",
                "Mois retenus": ", ".join(MONTHS_FR[m] for m in chosen),
                "Nombre de mois": n,
                "Départs de feu couverts": covered,
                "Total départs de feu": total_season_fires,
                "Couverture des départs (%)": fire_cover,
                "Journées à danger élevé couvertes": high_danger_covered,
                "Total journées à danger élevé": high_danger_total,
                "Couverture météo ≥ 3 (%)": weather_cover,
                "KPI 3.1 ≥ 80 %": status_label(fire_cover, TARGETS["kpi_3_fire"]),
                "KPI 3.2 ≥ 90 %": status_label(weather_cover, TARGETS["kpi_3_weather"]),
            })

        season_df = pd.DataFrame(season_rows)
        results["objectif_3_calendriers"] = season_df
        exports["objectif_3_calendriers"] = season_df
        exports["objectif_3_repartition_mensuelle"] = monthly

        m1, m2, m3 = st.columns(3)
        metric_card("Départs de feu dans la période", f"{total_season_fires:,}".replace(",", " "))
        metric_card("Mois le plus contributeur", monthly.iloc[0]["Mois"])
        metric_card("Part des 3 premiers mois", f"{monthly.head(3)['Part des départs (%)'].sum():.2f}%")

        st.markdown("#### Répartition mensuelle")
        monthly_chart = monthly.sort_values("_month")
        fig_month = px.bar(
            monthly_chart, x="Mois", y="Départs de feu",
            title="Départs de feu par mois",
            category_orders={"Mois": [MONTHS_FR[i] for i in range(1, 13)]},
        )
        st.plotly_chart(fig_month, use_container_width=True)

        st.markdown("#### Comparaison des calendriers")
        st.dataframe(
            season_df.style.format({
                "Couverture des départs (%)": "{:.2f}%",
                "Couverture météo ≥ 3 (%)": "{:.2f}%",
            }, na_rep="N/D").map(
                style_status, subset=["KPI 3.1 ≥ 80 %", "KPI 3.2 ≥ 90 %"]
            ),
            use_container_width=True, hide_index=True,
        )

        fig_season = go.Figure()
        fig_season.add_trace(go.Bar(
            x=season_df["Scénario"], y=season_df["Couverture des départs (%)"],
            name="Couverture des départs de feu",
        ))
        fig_season.add_trace(go.Scatter(
            x=season_df["Scénario"], y=season_df["Couverture météo ≥ 3 (%)"],
            name="Couverture des journées à danger élevé",
            mode="lines+markers",
        ))
        fig_season.add_hline(y=80, line_dash="dash", annotation_text="Cible KPI 3.1 : 80 %")
        fig_season.add_hline(y=90, line_dash="dot", annotation_text="Cible KPI 3.2 : 90 %")
        fig_season.update_layout(
            title="Performance comparée des calendriers",
            yaxis_title="Couverture (%)", yaxis_range=[0, 105],
        )
        st.plotly_chart(fig_season, use_container_width=True)

        st.markdown("#### Calendrier annuel des scénarios")
        calendar_matrix = []
        for n, months in selected_months.items():
            calendar_matrix.append({
                "Scénario": f"{n} mois",
                **{MONTHS_FR[m]: ("●" if m in months else "—") for m in range(1, 13)}
            })
        st.dataframe(pd.DataFrame(calendar_matrix), use_container_width=True, hide_index=True)

        if weather.empty:
            st.info("Charge les archives météo pour calculer le KPI 3.2 (couverture des journées à danger élevé).")
        st.caption(
            "Les mois sont sélectionnés selon leur contribution historique aux départs de feu. "
            "Le même ensemble de mois est ensuite utilisé pour évaluer la couverture météo. "
            "Les journées météo manquantes ne sont pas assimilées à des journées sans danger."
        )


# ===========================================================================
# SYNTHÈSE ET EXPORTS
# ===========================================================================

with tab4:
    st.subheader("Synthèse de validation")
    st.write(
        "Cette synthèse reprend les résultats calculés dans les onglets précédents. "
        "Une cible atteinte statistiquement ne vaut pas validation opérationnelle."
    )

    summary_rows = []
    for key, df in results.items():
        if key == "objectif_1_scenarios":
            for _, row in df.iterrows():
                summary_rows.append({
                    "Objectif": "1 — Ciblage territorial",
                    "Scénario": row["Scénario"],
                    "KPI": "Couverture départs ≥ 50 %",
                    "Résultat (%)": row["Couverture des départs (%)"],
                    "Cible (%)": 50,
                    "Statut": row["KPI 1.1 ≥ 50 %"],
                })
                summary_rows.append({
                    "Objectif": "1 — Ciblage territorial",
                    "Scénario": row["Scénario"],
                    "KPI": "Couverture forêt ≥ 30 %",
                    "Résultat (%)": row["Couverture forestière (%)"],
                    "Cible (%)": 30,
                    "Statut": row["KPI 1.2 ≥ 30 %"],
                })
        elif key == "objectif_2_seuils":
            for _, row in df.iterrows():
                summary_rows.append({
                    "Objectif": "2 — Seuil météo",
                    "Scénario": row["Seuil J+1"],
                    "KPI": "Captation départs ≥ 80 %",
                    "Résultat (%)": row["Taux de captation (%)"],
                    "Cible (%)": 80,
                    "Statut": row["KPI 2.1 ≥ 80 %"],
                })
                summary_rows.append({
                    "Objectif": "2 — Seuil météo",
                    "Scénario": row["Seuil J+1"],
                    "KPI": "Charge prévisionnelle ≤ 40 %",
                    "Résultat (%)": row["Charge prévisionnelle (%)"],
                    "Cible (%)": 40,
                    "Statut": row["KPI 2.2 ≤ 40 %"],
                })
        elif key == "objectif_3_calendriers":
            for _, row in df.iterrows():
                summary_rows.append({
                    "Objectif": "3 — Saisonnalité",
                    "Scénario": row["Scénario"],
                    "KPI": "Couverture départs ≥ 80 %",
                    "Résultat (%)": row["Couverture des départs (%)"],
                    "Cible (%)": 80,
                    "Statut": row["KPI 3.1 ≥ 80 %"],
                })
                summary_rows.append({
                    "Objectif": "3 — Saisonnalité",
                    "Scénario": row["Scénario"],
                    "KPI": "Couverture danger élevé ≥ 90 %",
                    "Résultat (%)": row["Couverture météo ≥ 3 (%)"],
                    "Cible (%)": 90,
                    "Statut": row["KPI 3.2 ≥ 90 %"],
                })

    if summary_rows:
        summary_df = pd.DataFrame(summary_rows)
        st.dataframe(
            summary_df.style.format({"Résultat (%)": "{:.2f}%"}, na_rep="N/D")
            .map(style_status, subset=["Statut"]),
            use_container_width=True, hide_index=True,
        )
        exports["synthese_validation"] = summary_df
    else:
        st.info("Les résultats apparaîtront ici après le calcul des objectifs.")

    st.markdown("#### Points de vigilance à valider avant décision SDIS")
    st.markdown(
        """
        - [ ] Vérifier la complétude des dates, communes et départements BDIFF.
        - [ ] Contrôler les doublons et les niveaux non numériques dans les archives météo.
        - [ ] Examiner les départs de feu sans correspondance météorologique.
        - [ ] Comparer la stabilité des résultats d'une année à l'autre.
        - [ ] Séparer, si possible, la période de construction du scénario et la période d'évaluation.
        - [ ] Confirmer que les capacités humaines, matérielles et territoriales permettent le scénario.
        - [ ] Faire valider les seuils et modalités de surveillance par le SDIS 31.
        """
    )

    if exports:
        st.markdown("#### Télécharger les résultats")
        excel_buffer = io.BytesIO()
        with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
            for sheet_name, dataframe in exports.items():
                safe_sheet = re.sub(r"[^A-Za-z0-9_]", "_", sheet_name)[:31]
                dataframe.to_excel(writer, sheet_name=safe_sheet, index=False)
        st.download_button(
            "⬇️ Télécharger tous les résultats (Excel)",
            data=excel_buffer.getvalue(),
            file_name="SDIS_Occitanie_validation_KPI.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )
        for name, dataframe in exports.items():
            st.download_button(
                f"CSV · {name}",
                data=dataframe.to_csv(index=False, sep=";", encoding="utf-8-sig").encode("utf-8-sig"),
                file_name=f"{name}.csv",
                mime="text/csv",
                key=f"download_{name}",
            )

st.divider()
st.caption(
    "SDIS Occitanie — outil d'analyse statistique exploratoire. "
    "Les indicateurs dépendent des fichiers et des mappings fournis. "
    "Aucune recommandation ne doit être appliquée sans validation opérationnelle."
)
