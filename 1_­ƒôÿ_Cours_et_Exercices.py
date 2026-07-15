import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from utils.db import init_db, enregistrer_progression, est_exercice_reussi
from utils.content_loader import CHAPITRES, get_chapitre_by_id

st.set_page_config(page_title="Cours & Exercices", page_icon="📘", layout="wide")
init_db()

st.title("📘 Cours & Exercices")

if not st.session_state.get("pseudo"):
    st.warning("⚠️ Connecte-toi depuis la page d'accueil pour que ta progression soit enregistrée. Tu peux quand même consulter les cours sans être connecté(e).")

# --- Sélecteur de chapitre ---
noms_chapitres = [f"{c['icone']} {c['titre']}" for c in CHAPITRES]
choix = st.sidebar.selectbox("Choisis un chapitre", noms_chapitres)
chapitre = CHAPITRES[noms_chapitres.index(choix)]

st.header(f"{chapitre['icone']} {chapitre['titre']}")

tab_cours, tab_exercices, tab_lien = st.tabs(["📖 Cours", "✏️ Exercices", "🚀 Data Science / Actuariat"])

# --- Onglet Cours ---
with tab_cours:
    for section in chapitre["cours"]:
        st.subheader(section["section"])
        st.markdown(section["contenu"])
        st.divider()

# --- Onglet Lien Data Science ---
with tab_lien:
    st.markdown(chapitre["lien_data_science"])

# --- Onglet Exercices ---
with tab_exercices:
    niveau = st.radio("Choisis un niveau de difficulté :", ["facile", "moyen", "difficile"],
                       horizontal=True, format_func=lambda x: {"facile": "🟢 Facile", "moyen": "🟡 Moyen", "difficile": "🔴 Difficile"}[x])

    exercices = chapitre["exercices"][niveau]
    pseudo = st.session_state.get("pseudo")

    if not exercices:
        st.info("Pas encore d'exercice à ce niveau pour ce chapitre.")
    else:
        for idx, ex in enumerate(exercices):
            deja_reussi = est_exercice_reussi(pseudo, chapitre["id"], niveau, idx) if pseudo else False
            titre_expander = f"Exercice {idx+1}" + (" ✅" if deja_reussi else "")
            with st.expander(titre_expander, expanded=False):
                st.markdown("**Énoncé :**")
                st.markdown(ex["enonce"])

                voir_correction = st.toggle("Afficher la correction", key=f"corr_{chapitre['id']}_{niveau}_{idx}")
                if voir_correction:
                    st.markdown("---")
                    st.markdown("**✅ Correction :**")
                    st.markdown(ex["correction"])

                    if pseudo:
                        st.markdown("---")
                        col1, col2 = st.columns([2, 2])
                        with col1:
                            reussi = st.checkbox("J'ai réussi cet exercice seul(e)", value=deja_reussi,
                                                  key=f"reussi_{chapitre['id']}_{niveau}_{idx}")
                        with col2:
                            note = st.slider("Ma compréhension (1 = faible, 5 = excellente)", 1, 5, 3,
                                              key=f"note_{chapitre['id']}_{niveau}_{idx}")
                        if st.button("💾 Enregistrer ma progression", key=f"save_{chapitre['id']}_{niveau}_{idx}"):
                            enregistrer_progression(pseudo, chapitre["id"], niveau, idx, reussi, note)
                            st.success("Progression enregistrée !")
                            st.rerun()
                    else:
                        st.caption("Connecte-toi sur la page d'accueil pour enregistrer ta progression sur cet exercice.")
