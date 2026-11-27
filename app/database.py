
"""Accès à la base de données : moteur SQLModel et session par requête."""

from sqlmodel import Session, SQLModel, create_engine

from app.config import DATABASE_URL

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)


def creer_tables() -> None:
    """Crée les tables manquantes."""
    from app import models

    SQLModel.metadata.create_all(engine)


def get_session():
    """Fournit une session de base de données par requête."""
    with Session(engine) as session:
        yield session
