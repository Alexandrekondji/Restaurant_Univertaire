
"""Couche métier : règles de gestion des commandes."""

from datetime import datetime
from zoneinfo import ZoneInfo

from sqlmodel import Session, select

from app.models import Plat, Commande, Utilisateur


class PlatIntrouvable(Exception):
    pass


class StockInsuffisant(Exception):
    pass


class CommandeFermee(Exception):
    pass


class QuantiteInvalide(Exception):
    pass


def commander(
    session: Session,
    plat_id: int,
    utilisateur: Utilisateur,
    quantite: int
) -> Commande:

    # 1. Vérifier la quantité
    if quantite <= 0:
        raise QuantiteInvalide()

    # 2. Vérifier que le plat existe
    plat = session.get(Plat, plat_id)

    if plat is None:
        raise PlatIntrouvable()

    # 3. Vérifier l'heure locale du restaurant
    maintenant = datetime.now(ZoneInfo("Africa/Douala"))

    # Déterminer l'heure limite selon la catégorie du plat
    if plat.categorie == "dejeuner":
        heure_limite = 10
    else:
        heure_limite = 18

    # Vérifier si les commandes sont encore ouvertes
    if maintenant.hour >= heure_limite:
        raise CommandeFermee()

    # 4. Vérifier le stock
    if quantite > plat.stock:
        raise StockInsuffisant()

    # 5. Créer la commande
    commande = Commande(
        plat_id=plat.id,
        utilisateur_id=utilisateur.id,
        nom_client=utilisateur.nom,
        email=utilisateur.email,
        quantite=quantite,
        cree_le=maintenant.replace(tzinfo=None)
    )

    # 6. Diminuer le stock
    plat.stock -= quantite

    session.add(plat)
    session.add(commande)
    session.commit()
    session.refresh(commande)

    return commande
