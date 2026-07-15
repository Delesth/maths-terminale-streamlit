import streamlit as st
import pandas as pd
import plotly.express as px
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from utils.db import init_db, get_progression_eleve, liste_eleves
from utils.content_loader import CHAPITRES, nb_total_exercices, get_chapitre_by_id

st.set_page_config(page_title="Ma Progression", page_icon="📊", layout="wide")
init_db()

st.title("📊 Ma Progression")

pseudo = st.session_state.get("pseudo")

if not pseudo:
    st.warning("⚠️ Connecte-toi depuis la page d'accueil pour voir ta progression.")
    eleves = liste_eleves()
    if eleves:
        st.caption("Élèves déjà enregistrés : " + ", ".join(eleves))
    st.stop()

st.success(f"Progression de **{pseudo}**")

progression = get_progression_eleve(pseudo)
df = pd.DataFrame(progression)

total_exercices_global = sum(nb_total_exercices(c) for c in CHAPITRES)

if df.empty:
    st.info("Aucun exercice enregistré pour l'instant. Rends-toi sur la page **Cours & Exercices** pour commencer !")
    st.stop()

nb_reussis = int(df["reussi"].sum())
nb_tentes = len(df)
taux_reussite = round(100 * nb_reussis / nb_tentes, 1) if nb_tentes else 0

# --- Indicateurs clés ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("Exercices réussis", f"{nb_reussis} / {total_exercices_global}")
c2.metric("Exercices tentés", nb_tentes)
c3.metric("Taux de réussite", f"{taux_reussite} %")
c4.metric("Auto-évaluation moyenne", f"{round(df['auto_evaluation'].mean(), 1)} / 5")

st.progress(min(nb_reussis / total_exercices_global, 1.0),
            text=f"Avancement global : {nb_reussis}/{total_exercices_global} exercices réussis")

st.divider()

# --- Progression par chapitre ---
st.subheader("📚 Progression par chapitre")

lignes = []
for chap in CHAPITRES:
    total_chap = nb_total_exercices(chap)
    df_chap = df[df["chapitre"] == chap["id"]]
    reussis_chap = int(df_chap["reussi"].sum()) if not df_chap.empty else 0
    lignes.append({
        "Chapitre": f"{chap['icone']} {chap['titre']}",
        "Réussis": reussis_chap,
        "Total": total_chap,
        "Pourcentage": round(100 * reussis_chap / total_chap, 1) if total_chap else 0,
    })

df_chapitres = pd.DataFrame(lignes)

fig = px.bar(df_chapitres, x="Pourcentage", y="Chapitre", orientation="h",
             text="Pourcentage", range_x=[0, 100],
             labels={"Pourcentage": "% d'exercices réussis"},
             color="Pourcentage", color_continuous_scale="Teal")
fig.update_traces(texttemplate="%{text}%", textposition="outside")
fig.update_layout(yaxis={"categoryorder": "total ascending"}, coloraxis_showscale=False, height=450)
st.plotly_chart(fig, use_container_width=True)

st.dataframe(df_chapitres.set_index("Chapitre"), use_container_width=True)

st.divider()

# --- Répartition par niveau de difficulté ---
st.subheader("🎯 Répartition par niveau de difficulté")
col1, col2 = st.columns(2)

with col1:
    df_niveau = df.groupby("niveau")["reussi"].sum().reindex(["facile", "moyen", "difficile"]).fillna(0).reset_index()
    df_niveau.columns = ["Niveau", "Réussis"]
    df_niveau["Niveau"] = df_niveau["Niveau"].map({"facile": "🟢 Facile", "moyen": "🟡 Moyen", "difficile": "🔴 Difficile"})
    fig2 = px.pie(df_niveau, names="Niveau", values="Réussis", hole=0.4,
                  color="Niveau",
                  color_discrete_map={"🟢 Facile": "#2ecc71", "🟡 Moyen": "#f1c40f", "🔴 Difficile": "#e74c3c"})
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.markdown("**Historique récent :**")
    df_recent = df.sort_values("horodatage", ascending=False).head(10).copy()
    df_recent["Chapitre"] = df_recent["chapitre"].apply(
        lambda cid: get_chapitre_by_id(cid)["titre"] if get_chapitre_by_id(cid) else cid)
    df_recent["Statut"] = df_recent["reussi"].apply(lambda r: "✅ Réussi" if r else "❌ À revoir")
    st.dataframe(
        df_recent[["Chapitre", "niveau", "Statut", "auto_evaluation", "horodatage"]].rename(
            columns={"niveau": "Niveau", "auto_evaluation": "Auto-éval (/5)", "horodatage": "Date"}),
        use_container_width=True, hide_index=True,
    )

st.divider()

# --- Badges / chapitres complétés ---
chapitres_complets = df_chapitres[df_chapitres["Pourcentage"] == 100]
if not chapitres_complets.empty:
    st.subheader("🏆 Chapitres maîtrisés à 100 %")
    for _, row in chapitres_complets.iterrows():
        st.success(f"{row['Chapitre']} — tous les exercices réussis !")
else:
    st.caption("💡 Astuce : termine tous les exercices d'un chapitre pour débloquer un badge de maîtrise !")
