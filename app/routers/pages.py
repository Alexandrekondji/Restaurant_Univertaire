
"""Pages HTML du restaurant universitaire."""
from fastapi import APIRouter, Request, Depends
from sqlmodel import Session, select

from app.templating import templates
from app.database import get_session
from app.models import Plat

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
            "menus": menus
        }
    )
