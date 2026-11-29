
"""Point d'entrée de l'application Restaurant UAC."""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app.config import NOM_APPLICATION, SECRET_KEY
from app.database import creer_tables, mettre_a_jour_categories
from app.demo import inserer_donnees_demo, creer_administrateur
from app.routers import pages, auth




@asynccontextmanager
async def cycle_de_vie(app: FastAPI):
    """Prépare la base de données au démarrage."""
    creer_tables()
    inserer_donnees_demo()
    mettre_a_jour_categories()
    creer_administrateur()
    yield



app = FastAPI(
    title=f"API {NOM_APPLICATION}",
    version="1.0",
    lifespan=cycle_de_vie
)

app.add_middleware(
    SessionMiddleware,
    secret_key=SECRET_KEY,
    same_site="lax",
    https_only=False
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(pages.router)
app.include_router(auth.router)
