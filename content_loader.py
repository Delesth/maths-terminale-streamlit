"""
Registre central de tous les chapitres.
Chaque chapitre est un dict avec la structure :
{
    "id": "suites",
    "titre": "Suites numériques",
    "icone": "🔢",
    "cours": [ {"section": str, "contenu": str (markdown/LaTeX)} , ... ],
    "lien_data_science": str (markdown),
    "exercices": {
        "facile":    [ {"enonce": str, "correction": str}, ... ],
        "moyen":     [ ... ],
        "difficile": [ ... ],
    }
}
"""
from content import (
    ch01_suites,
    ch02_limites_continuite,
    ch03_derivation,
    ch04_exponentielle_logarithme,
    ch05_primitives_integrales,
    ch06_probabilites_conditionnelles,
    ch07_lois_probabilites,
    ch08_geometrie_espace,
    ch09_nombres_complexes,
)

CHAPITRES = [
    ch01_suites.CHAPITRE,
    ch02_limites_continuite.CHAPITRE,
    ch03_derivation.CHAPITRE,
    ch04_exponentielle_logarithme.CHAPITRE,
    ch05_primitives_integrales.CHAPITRE,
    ch06_probabilites_conditionnelles.CHAPITRE,
    ch07_lois_probabilites.CHAPITRE,
    ch08_geometrie_espace.CHAPITRE,
    ch09_nombres_complexes.CHAPITRE,
]


def get_chapitre_by_id(chapitre_id: str):
    for c in CHAPITRES:
        if c["id"] == chapitre_id:
            return c
    return None


def nb_total_exercices(chapitre):
    return sum(len(v) for v in chapitre["exercices"].values())


def nb_total_exercices_tous_chapitres():
    return sum(nb_total_exercices(c) for c in CHAPITRES)
