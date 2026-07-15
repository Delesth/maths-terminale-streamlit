import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from utils.content_loader import CHAPITRES

st.set_page_config(page_title="Data Science & Actuariat", page_icon="🚀", layout="wide")

st.title("🚀 Maths de Terminale → Data Science & Actuariat")
st.markdown("""
Cette page rassemble, chapitre par chapitre, les liens concrets entre les notions du programme de Terminale
et les métiers de **data scientist** et d'**actuaire**. L'objectif : comprendre *pourquoi* on apprend ces notions,
au-delà du bac.
""")

st.divider()

st.subheader("🗺️ Vue d'ensemble : quelle notion sert à quoi ?")
apercu = {
    "Suites numériques": "Intérêts composés, actualisation, algorithmes itératifs (descente de gradient)",
    "Limites et continuité": "Recherche de racine (dichotomie), stabilité numérique, croissances comparées",
    "Dérivation et convexité": "Descente de gradient, optimisation de fonctions de coût, convexité obligataire",
    "Exponentielle / logarithme": "Régression logistique, log-vraisemblance, actualisation continue, mortalité",
    "Primitives et intégrales": "Densités de probabilité, AUC-ROC, actualisation de flux financiers",
    "Probabilités conditionnelles": "Théorème de Bayes, classifieurs bayésiens, tarification actuarielle",
    "Lois de probabilité": "Loi des grands nombres (mutualisation), VaR, Solvabilité II, A/B testing",
    "Géométrie dans l'espace": "Produit scalaire (réseaux de neurones), SVM, PCA / réduction de dimension",
    "Nombres complexes": "Transformée de Fourier, séries temporelles, systèmes dynamiques",
}
st.table(apercu)

st.divider()

for chap in CHAPITRES:
    with st.container(border=True):
        st.subheader(f"{chap['icone']} {chap['titre']}")
        st.markdown(chap["lien_data_science"])

st.divider()

st.subheader("📌 Pour aller plus loin")
st.markdown("""
- **Data Scientist** : après le bac, une prépa MP2I/MPSI, une licence de maths/informatique, ou une école d'ingénieur
  menant vers un Master en data science / machine learning est le parcours le plus courant.
- **Actuaire** : le métier nécessite le plus souvent une formation reconnue par l'Institut des Actuaires (écoles
  d'actuariat, certains masters universitaires), avec un socle très fort en probabilités, statistiques et finance.
- Dans les deux cas, la maîtrise solide des **probabilités**, de l'**analyse** (dérivation/intégration) et du
  **calcul matriciel/vectoriel** dès la Terminale est un vrai avantage pour la suite des études.
""")
