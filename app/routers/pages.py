
"""Pages HTML du restaurant universitaire."""

from fastapi import APIRouter, Request, Depends, HTTPException, Form
from fastapi.responses import RedirectResponse
from sqlmodel import Session, select


from app.templating import templates
from app.database import get_session
from app.models import Plat, Commande
from app.securite import utilisateur_optionnel, administrateur_requis
from app.services import (
    commander,
    PlatIntrouvable,
    StockInsuffisant,
    CommandeFermee,
    QuantiteInvalide
)

router = APIRouter()

JOURS_SEMAINE = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"]


@router.get("/api/sante")
def sante():
    return {"statut": "ok"}


@router.get("/")
def accueil(
    request: Request,
    session: Session = Depends(get_session)
):
    utilisateur = utilisateur_optionnel(request, session)

    # L'administrateur est automatiquement dirigé vers son panneau.
    if utilisateur is not None and utilisateur.role == "admin":
        return RedirectResponse("/admin", status_code=303)

    plats = session.exec(select(Plat)).all()

    menus = {
        jour: [plat for plat in plats if plat.jour == jour]
        for jour in JOURS_SEMAINE
    }

    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "jours": JOURS_SEMAINE,
            "menus": menus,
            "utilisateur": utilisateur
        }
    )


@router.get("/plats/{jour}/{plat_id}")
def detail_plat(
    request: Request,
    jour: str,
    plat_id: int,
    session: Session = Depends(get_session)
):
    plat = session.get(Plat, plat_id)

    if plat is None or plat.jour.lower() != jour.lower():
        raise HTTPException(
            status_code=404,
            detail="Plat introuvable"
        )

    return templates.TemplateResponse(
        request,
        "detail_plat.html",
        {
            "plat": plat,
            "utilisateur": utilisateur_optionnel(request, session)
        }
    )


@router.post("/plats/{jour}/{plat_id}/commander")
def passer_commande(
    request: Request,
    jour: str,
    plat_id: int,
    quantite: int = Form(...),
    session: Session = Depends(get_session)
):
    utilisateur = utilisateur_optionnel(request, session)

    if utilisateur is None:
        return RedirectResponse(
            f"/connexion?suivant=/plats/{jour}/{plat_id}",
            status_code=303
        )

    try:
        commande = commander(
            session,
            plat_id,
            utilisateur,
            quantite
        )

    except PlatIntrouvable:
        raise HTTPException(status_code=404, detail="Plat introuvable")

    except StockInsuffisant:
        raise HTTPException(status_code=409, detail="Stock insuffisant")

    except CommandeFermee:
        raise HTTPException(status_code=409, detail="Les commandes sont fermées")

    except QuantiteInvalide:
        raise HTTPException(status_code=422, detail="Quantité invalide")

    return RedirectResponse(
        f"/plats/{jour}/{plat_id}?commande=success",
        status_code=303
    )


@router.get("/admin")
def panneau_administration(
    request: Request,
    administrateur = Depends(administrateur_requis),
    session: Session = Depends(get_session)
):
    """Page réservée à l'administrateur."""

    plats = session.exec(select(Plat)).all()

    return templates.TemplateResponse(
        request,
        "admin.html",
        {
            "plats": plats,
            "administrateur": administrateur
        }
    )


@router.get("/admin/plats/ajouter")
def formulaire_ajouter_plat(
    request: Request,
    administrateur=Depends(administrateur_requis)
):
    """Affiche le formulaire d'ajout d'un plat."""

    return templates.TemplateResponse(
        request,
        "admin_ajouter.html",
        {"administrateur": administrateur}
    )


@router.post("/admin/plats/ajouter")
def ajouter_plat(
    nom: str = Form(...),
    description: str = Form(""),
    jour: str = Form(...),
    prix: float = Form(...),
    stock: int = Form(...),
    categorie: str = Form(...),
    administrateur=Depends(administrateur_requis),
    session: Session = Depends(get_session)
):
    """Enregistre un nouveau plat."""

    jours_autorises = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"]
    categories_autorisees = ["dejeuner", "autre"]

    if (
        not nom.strip()
        or jour not in jours_autorises
        or categorie not in categories_autorisees
        or prix <= 0
        or stock < 0
    ):
        raise HTTPException(
            status_code=422,
            detail="Informations du plat invalides."
        )

    nouveau_plat = Plat(
        nom=nom.strip(),
        description=description.strip(),
        jour=jour,
        prix=prix,
        stock=stock,
        categorie=categorie
    )

    session.add(nouveau_plat)
    session.commit()

    return RedirectResponse(
        "/admin",
        status_code=303
    )

@router.get("/admin/plats/modifier/{plat_id}")
def formulaire_modifier_plat(
    plat_id: int,
    request: Request,
    administrateur=Depends(administrateur_requis),
    session: Session = Depends(get_session)
):
    plat = session.get(Plat, plat_id)

    if plat is None:
        raise HTTPException(
            status_code=404,
            detail="Plat introuvable."
        )

    return templates.TemplateResponse(
        request,
        "admin_modifier.html",
        {
            "plat": plat,
            "administrateur": administrateur
        }
    )


@router.post("/admin/plats/modifier/{plat_id}")
def modifier_plat(
    plat_id: int,
    nom: str = Form(...),
    description: str = Form(""),
    jour: str = Form(...),
    prix: float = Form(...),
    stock: int = Form(...),
    categorie: str = Form(...),
    administrateur=Depends(administrateur_requis),
    session: Session = Depends(get_session)
):
    plat = session.get(Plat, plat_id)

    if plat is None:
        raise HTTPException(
            status_code=404,
            detail="Plat introuvable."
        )

    jours_autorises = [
        "Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"
    ]
    categories_autorisees = ["dejeuner", "autre"]

    if (
        not nom.strip()
        or jour not in jours_autorises
        or categorie not in categories_autorisees
        or prix <= 0
        or stock < 0
    ):
        raise HTTPException(
            status_code=422,
            detail="Informations du plat invalides."
        )

    plat.nom = nom.strip()
    plat.description = description.strip()
    plat.jour = jour
    plat.prix = prix
    plat.stock = stock
    plat.categorie = categorie

    session.add(plat)
    session.commit()

    return RedirectResponse("/admin", status_code=303)

@router.post("/admin/plats/supprimer/{plat_id}")
def supprimer_plat(
    plat_id: int,
    administrateur=Depends(administrateur_requis),
    session: Session = Depends(get_session)
):
    plat = session.get(Plat, plat_id)

    if plat is None:
        raise HTTPException(
            status_code=404,
            detail="Plat introuvable."
        )

    commande_existante = session.exec(
        select(Commande).where(Commande.plat_id == plat_id)
    ).first()

    if commande_existante:
        raise HTTPException(
            status_code=409,
            detail="Impossible de supprimer ce plat : il possède déjà des commandes."
        )

    session.delete(plat)
    session.commit()

    return RedirectResponse("/admin", status_code=303)

    