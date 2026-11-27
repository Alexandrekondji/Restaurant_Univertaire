
"""Modèles persistants (tables) de l'application."""
from datetime import datetime

from pydantic import NaiveDatetime
from sqlmodel import Field, SQLModel


class Plat(SQLModel, table=True):
    """Un plat proposé par le restaurant universitaire."""

    id: int | None = Field(default=None, primary_key=True)
    nom: str = Field(max_length=120)
    description: str = Field(default="", max_length=2000)
    jour: str = Field(max_length=20, index=True)
    prix: float
    stock: int


class Commande(SQLModel, table=True):
    """Une commande passée par un utilisateur."""

    id: int | None = Field(default=None, primary_key=True)
    plat_id: int = Field(foreign_key="plat.id", index=True)
    nom_client: str = Field(max_length=120)
    email: str = Field(max_length=120)
    quantite: int
    cree_le: NaiveDatetime = Field(default_factory=datetime.now)
