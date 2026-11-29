
"""Données de démonstration et création du premier administrateur."""

from sqlmodel import Session, select

from app.database import engine
from app.models import Plat, Utilisateur
from app.config import ADMIN_NOM, ADMIN_EMAIL, ADMIN_PASSWORD
from app.securite import hacher_mot_de_passe


def inserer_donnees_demo() -> None:
    with Session(engine) as session:
        if session.exec(select(Plat)).first() is not None:
            return

        session.add_all([
            # Lundi
            Plat(nom="Riz sauce tomate", description="Riz accompagné de sauce tomate.", jour="Lundi", prix=1000, stock=50, categorie="dejeuner"),
            Plat(nom="Poulet DG", description="Poulet accompagné de légumes et de plantains.", jour="Lundi", prix=1500, stock=40, categorie="dejeuner"),
            Plat(nom="Haricots et plantains", description="Haricots accompagnés de plantains mûrs.", jour="Lundi", prix=800, stock=45, categorie="dejeuner"),

            # Mardi
            Plat(nom="Spaghetti", description="Spaghetti à la sauce tomate.", jour="Mardi", prix=1000, stock=50, categorie="dejeuner"),
            Plat(nom="Poisson braisé", description="Poisson accompagné de bâton de manioc.", jour="Mardi", prix=2000, stock=30, categorie="dejeuner"),
            Plat(nom="Riz sauté", description="Riz sauté aux légumes.", jour="Mardi", prix=1200, stock=40, categorie="dejeuner"),

            # Mercredi
            Plat(nom="Eru et waterfufu", description="Plat traditionnel camerounais.", jour="Mercredi", prix=1500, stock=35, categorie="dejeuner"),
            Plat(nom="Riz sauce arachide", description="Riz accompagné de sauce arachide.", jour="Mercredi", prix=1200, stock=45, categorie="dejeuner"),
            Plat(nom="Macaroni", description="Macaroni à la sauce tomate.", jour="Mercredi", prix=1000, stock=50, categorie="dejeuner"),

            # Jeudi
            Plat(nom="Riz sauce jaune", description="Riz accompagné de sauce jaune.", jour="Jeudi", prix=1200, stock=40, categorie="dejeuner"),
            Plat(nom="Poulet rôti", description="Poulet rôti accompagné de plantains.", jour="Jeudi", prix=1800, stock=30, categorie="dejeuner"),
            Plat(nom="Couscous de maïs et légumes", description="Couscous accompagné de légumes.", jour="Jeudi", prix=1000, stock=40, categorie="dejeuner"),

            # Vendredi
            Plat(nom="Riz sauce pistache", description="Riz accompagné de sauce pistache.", jour="Vendredi", prix=1200, stock=45, categorie="dejeuner"),
            Plat(nom="Poisson sauce tomate", description="Poisson accompagné de sauce tomate.", jour="Vendredi", prix=1500, stock=35, categorie="dejeuner"),
            Plat(nom="Plantains et haricots", description="Plantains mûrs accompagnés de haricots.", jour="Vendredi", prix=1000, stock=45, categorie="dejeuner"),
        ])

        session.commit()


def creer_administrateur() -> None:
    """Crée le premier administrateur si les identifiants sont configurés."""

    if not ADMIN_EMAIL or not ADMIN_PASSWORD:
        print("Administrateur non créé : identifiants non configurés.")
        return

    with Session(engine) as session:
        email = ADMIN_EMAIL.strip().lower()

        utilisateur = session.exec(
            select(Utilisateur).where(Utilisateur.email == email)
        ).first()

        if utilisateur is not None:
            print("Un compte existe déjà avec cet e-mail. Aucun changement effectué.")
            return

        administrateur = Utilisateur(
            nom=ADMIN_NOM,
            email=email,
            mot_de_passe_hash=hacher_mot_de_passe(ADMIN_PASSWORD),
            role="admin"
        )

        session.add(administrateur)
        session.commit()

        print("Compte administrateur créé avec succès.")
