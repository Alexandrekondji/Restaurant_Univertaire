
"""Accès à la base de données : moteur SQLModel et session par requête."""

from sqlmodel import Session, SQLModel, create_engine

from app.config import DATABASE_URL
from sqlalchemy import inspect, text

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)



def creer_tables() -> None:
    """Crée les tables manquantes et met à jour la table Plat."""
    from app import models

    SQLModel.metadata.create_all(engine)

    # Migration de la base SQLite
    if engine.dialect.name == "sqlite":
        with engine.begin() as connexion:
            colonnes = {
                colonne["name"]
                for colonne in inspect(connexion).get_columns("plat")
            }

            if "categorie" not in colonnes:
                connexion.execute(
                    text(
                        "ALTER TABLE plat "
                        "ADD COLUMN categorie VARCHAR(30) "
                        "NOT NULL DEFAULT 'autre'"
                    )
                )



def get_session():
    """Fournit une session de base de données par requête."""
    with Session(engine) as session:
        yield session


def mettre_a_jour_categories() -> None:
    """Attribue la catégorie déjeuner aux anciens plats de démonstration."""
    with engine.begin() as connexion:
        connexion.execute(
            text(
                "UPDATE plat SET categorie = 'dejeuner' "
                "WHERE nom IN ("
                "'Riz sauce tomate', 'Poulet DG', 'Haricots et plantains', "
                "'Spaghetti', 'Poisson braisé', 'Riz sauté', "
                "'Eru et waterfufu', 'Riz sauce arachide', 'Macaroni', "
                "'Riz sauce jaune', 'Poulet rôti', "
                "'Couscous de maïs et légumes', "
                "'Riz sauce pistache', 'Poisson sauce tomate', "
                "'Plantains et haricots'"
                ")"
            )
        )
