"""
Gestion de la persistance : élèves, progression par chapitre/niveau/exercice.
Utilise SQLite (fichier local) : aucune installation de serveur nécessaire.
"""
import sqlite3
import os
from datetime import datetime
from contextlib import contextmanager

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "progression.db")


@contextmanager
def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS eleves (
                pseudo TEXT PRIMARY KEY,
                cree_le TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS progression (
                pseudo TEXT,
                chapitre TEXT,
                niveau TEXT,
                exercice_idx INTEGER,
                reussi INTEGER,
                auto_evaluation INTEGER,
                horodatage TEXT,
                PRIMARY KEY (pseudo, chapitre, niveau, exercice_idx)
            )
        """)


def creer_ou_recuperer_eleve(pseudo: str):
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM eleves WHERE pseudo = ?", (pseudo,)).fetchone()
        if row is None:
            conn.execute(
                "INSERT INTO eleves (pseudo, cree_le) VALUES (?, ?)",
                (pseudo, datetime.now().isoformat()),
            )


def enregistrer_progression(pseudo: str, chapitre: str, niveau: str, exercice_idx: int,
                             reussi: bool, auto_evaluation: int):
    """auto_evaluation : note de 1 à 5 que l'élève se donne sur sa compréhension."""
    with get_conn() as conn:
        conn.execute("""
            INSERT INTO progression (pseudo, chapitre, niveau, exercice_idx, reussi, auto_evaluation, horodatage)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(pseudo, chapitre, niveau, exercice_idx)
            DO UPDATE SET reussi=excluded.reussi,
                          auto_evaluation=excluded.auto_evaluation,
                          horodatage=excluded.horodatage
        """, (pseudo, chapitre, niveau, exercice_idx, int(reussi), auto_evaluation, datetime.now().isoformat()))


def get_progression_eleve(pseudo: str):
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM progression WHERE pseudo = ?", (pseudo,)).fetchall()
        return [dict(r) for r in rows]


def est_exercice_reussi(pseudo: str, chapitre: str, niveau: str, exercice_idx: int) -> bool:
    with get_conn() as conn:
        row = conn.execute("""
            SELECT reussi FROM progression
            WHERE pseudo=? AND chapitre=? AND niveau=? AND exercice_idx=?
        """, (pseudo, chapitre, niveau, exercice_idx)).fetchone()
        return bool(row["reussi"]) if row else False


def liste_eleves():
    with get_conn() as conn:
        rows = conn.execute("SELECT pseudo FROM eleves ORDER BY pseudo").fetchall()
        return [r["pseudo"] for r in rows]
