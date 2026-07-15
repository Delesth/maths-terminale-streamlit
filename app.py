import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from utils.db import init_db, creer_ou_recuperer_eleve
from utils.content_loader import CHAPITRES, nb_total_exercices_tous_chapitres

st.set_page_config(
    page_title="Maths Terminale — Cours & Exercices",
    page_icon="🧮",
    layout="wide",
)

init_db()

if "pseudo" not in st.session_state:
    st.session_state.pseudo = None

st.title("🧮 Maths Terminale — Spécialité")
st.caption("Cours complets, exercices corrigés par niveau, suivi de progression, et un éclairage Data Science / Actuariat sur chaque notion.")

# --- Connexion élève ---
with st.container(border=True):
    st.subheader("👋 Connexion")
    if st.session_state.pseudo:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.success(f"Connecté(e) en tant que **{st.session_state.pseudo}**")
        with col2:
            if st.button("Se déconnecter", use_container_width=True):
                st.session_state.pseudo = None
                st.rerun()
    else:
        col1, col2 = st.columns([3, 1])
        with col1:
            pseudo = st.text_input("Choisis un pseudo pour suivre ta progression (aucun mot de passe requis)",
                                    placeholder="ex : Camille_TermS")
        with col2:
            st.write("")
            st.write("")
            if st.button("Se connecter", type="primary", use_container_width=True):
                if pseudo.strip():
                    creer_ou_recuperer_eleve(pseudo.strip())
                    st.session_state.pseudo = pseudo.strip()
                    st.rerun()
                else:
                    st.warning("Merci d'entrer un pseudo.")

st.divider()

# --- Vue d'ensemble des chapitres ---
st.subheader("📚 Chapitres disponibles")
st.write(f"**{len(CHAPITRES)} chapitres** — **{nb_total_exercices_tous_chapitres()} exercices corrigés** au total, répartis sur 3 niveaux (facile / moyen / difficile).")

cols = st.columns(3)
for i, chap in enumerate(CHAPITRES):
    with cols[i % 3]:
        with st.container(border=True):
            st.markdown(f"### {chap['icone']} {chap['titre']}")
            n_ex = sum(len(v) for v in chap["exercices"].values())
            st.caption(f"{len(chap['cours'])} sections de cours · {n_ex} exercices")

st.divider()

st.subheader("🎯 Pourquoi ce site en plus du cours classique ?")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("**📘 Cours + exercices corrigés**\n\nToutes les notions du programme de Terminale spécialité mathématiques, avec des exercices classés par niveau de difficulté et corrigés en détail.")
with c2:
    st.markdown("**📊 Suivi de progression**\n\nChaque exercice résolu est enregistré. Un tableau de bord visuel te montre ta progression chapitre par chapitre, niveau par niveau.")
with c3:
    st.markdown("**🚀 Lien avec la Data Science / Actuariat**\n\nChaque chapitre explique concrètement où cette notion est utilisée dans les métiers de data scientist ou d'actuaire — pour donner du sens à ce que tu apprends.")

st.info("👉 Utilise le menu à gauche pour accéder aux pages **Cours & Exercices**, **Ma Progression** et **Data Science & Actuariat**.")
