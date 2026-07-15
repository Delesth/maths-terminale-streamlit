# 🧮 Maths Terminale — Cours, Exercices & Progression

Application Streamlit destinée aux élèves de **Terminale spécialité mathématiques** (voie scientifique),
avec un focus particulier sur les liens entre les notions du programme et les métiers de
**data scientist** et d'**actuaire**.

## ✨ Fonctionnalités

- **9 chapitres** couvrant le programme : suites, limites/continuité, dérivation/convexité,
  exponentielle/logarithme, primitives/intégrales, probabilités conditionnelles, lois de probabilité
  (binomiale, loi normale, grands nombres), géométrie dans l'espace, nombres complexes.
- **44 exercices corrigés**, répartis en 3 niveaux de difficulté (🟢 facile, 🟡 moyen, 🔴 difficile).
- **Suivi de progression** persistant (base SQLite locale) : connexion par simple pseudo (pas de mot de
  passe), enregistrement des exercices réussis et d'une auto-évaluation, tableau de bord visuel
  (graphiques Plotly, badges de chapitres maîtrisés).
- **Page dédiée "Data Science & Actuariat"** qui explique, pour chaque chapitre, en quoi la notion
  étudiée est directement utile dans ces deux métiers.

## 🚀 Installation et lancement

```bash
# 1. Installer les dépendances (Python 3.9+ recommandé)
pip install -r requirements.txt

# 2. Lancer l'application
streamlit run app.py
```

L'application s'ouvre automatiquement dans le navigateur à l'adresse `http://localhost:8501`.

## 📁 Structure du projet

```
maths_terminale/
├── app.py                          # Page d'accueil (connexion élève)
├── pages/
│   ├── 1_📘_Cours_et_Exercices.py  # Cours + exercices par chapitre/niveau
│   ├── 2_📊_Ma_Progression.py      # Tableau de bord de progression
│   └── 3_🚀_Data_Science_et_Actuariat.py
├── content/                        # Un fichier par chapitre (cours + exercices)
├── utils/
│   ├── db.py                       # Persistance SQLite (élèves + progression)
│   └── content_loader.py           # Registre central des chapitres
├── data/
│   └── progression.db              # Base créée automatiquement au premier lancement
└── requirements.txt
```

## ➕ Ajouter un chapitre ou un exercice

Chaque chapitre est un simple fichier Python dans `content/`, avec un dictionnaire `CHAPITRE` structuré
(cours, lien data science, exercices par niveau). Pour ajouter un chapitre :

1. Crée un fichier `content/chXX_mon_chapitre.py` sur le modèle des chapitres existants.
2. Importe-le et ajoute-le à la liste `CHAPITRES` dans `utils/content_loader.py`.

## 💾 Progression et confidentialité

La progression est stockée localement dans un fichier SQLite (`data/progression.db`). Il n'y a pas de
mot de passe : le "pseudo" sert uniquement d'identifiant pour retrouver sa progression d'une session à
l'autre sur la même machine. Pour un déploiement multi-élèves partagé (ex : Streamlit Community Cloud),
chaque élève doit utiliser un pseudo unique.
