
"""Point d'entrée de l'application Restaurant UAC."""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import NOM_APPLICATION
from app.database import creer_tables
from app.demo import inserer_donnees_demo
from app.routers import pages


@asynccontextmanager
async def cycle_de_vie(app: FastAPI):
    """Prépare la base de données au démarrage."""
    creer_tables()
    inserer_donnees_demo()
    yield


app = FastAPI(
    title=f"API {NOM_APPLICATION}",
    version="1.0",
    lifespan=cycle_de_vie
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(pages.router)
