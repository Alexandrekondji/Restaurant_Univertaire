
"""Données de démonstration, insérées au premier démarrage si la base est vide."""

from sqlmodel import Session, select

from app.database import engine
from app.models import Plat


def inserer_donnees_demo() -> None:
    with Session(engine) as session:
        if session.exec(select(Plat)).first() is not None:
            return

        session.add_all([
            # Lundi
            Plat(nom="Riz sauce tomate", description="Riz accompagné de sauce tomate.", jour="Lundi", prix=1000, stock=50),
            Plat(nom="Poulet DG", description="Poulet accompagné de légumes et de plantains.", jour="Lundi", prix=1500, stock=40),
            Plat(nom="Haricots et plantains", description="Haricots accompagnés de plantains mûrs.", jour="Lundi", prix=800, stock=45),

            # Mardi
            Plat(nom="Spaghetti", description="Spaghetti à la sauce tomate.", jour="Mardi", prix=1000, stock=50),
            Plat(nom="Poisson braisé", description="Poisson accompagné de bâton de manioc.", jour="Mardi", prix=2000, stock=30),
            Plat(nom="Riz sauté", description="Riz sauté aux légumes.", jour="Mardi", prix=1200, stock=40),

            # Mercredi
            Plat(nom="Eru et waterfufu", description="Plat traditionnel camerounais.", jour="Mercredi", prix=1500, stock=35),
            Plat(nom="Riz sauce arachide", description="Riz accompagné de sauce arachide.", jour="Mercredi", prix=1200, stock=45),
            Plat(nom="Macaroni", description="Macaroni à la sauce tomate.", jour="Mercredi", prix=1000, stock=50),

            # Jeudi
            Plat(nom="Riz sauce jaune", description="Riz accompagné de sauce jaune.", jour="Jeudi", prix=1200, stock=40),
            Plat(nom="Poulet rôti", description="Poulet rôti accompagné de plantains.", jour="Jeudi", prix=1800, stock=30),
            Plat(nom="Couscous de maïs et légumes", description="Couscous accompagné de légumes.", jour="Jeudi", prix=1000, stock=40),

            # Vendredi
            Plat(nom="Riz sauce pistache", description="Riz accompagné de sauce pistache.", jour="Vendredi", prix=1200, stock=45),
            Plat(nom="Poisson sauce tomate", description="Poisson accompagné de sauce tomate.", jour="Vendredi", prix=1500, stock=35),
            Plat(nom="Plantains et haricots", description="Plantains mûrs accompagnés de haricots.", jour="Vendredi", prix=1000, stock=45),
        ])

        session.commit()
