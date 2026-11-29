
"""Modèles persistants (tables) de l'application."""
from datetime import datetime

from pydantic import NaiveDatetime
from sqlmodel import Field, SQLModel



class Utilisateur(SQLModel, table=True):
    """Un utilisateur du restaurant universitaire."""

    id: int | None = Field(default=None, primary_key=True)
    nom: str = Field(max_length=120)
    email: str = Field(max_length=120, unique=True, index=True)
    mot_de_passe_hash: str = Field(max_length=255)
    role: str = Field(default="etudiant", max_length=30)



class Plat(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nom: str = Field(max_length=120)
    description: str = Field(default="", max_length=2000)
    jour: str = Field(max_length=20, index=True)
    prix: float
    stock: int
    categorie: str = Field(default="autre", max_length=30)


class Commande(SQLModel, table=True):
    """Une commande passée par un utilisateur."""

    id: int | None = Field(default=None, primary_key=True)
    plat_id: int = Field(foreign_key="plat.id", index=True)
    utilisateur_id: int = Field(foreign_key="utilisateur.id", index=True)
    nom_client: str = Field(max_length=120)
    email: str = Field(max_length=120)
    quantite: int
    cree_le: NaiveDatetime = Field(default_factory=datetime.now)
    
