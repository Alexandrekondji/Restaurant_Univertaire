
"""Configuration de l'application."""
import os
from dotenv import load_dotenv

load_dotenv()

# Base de données
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./restaurantu.db")

# Sécurité des sessions
SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "cle-de-developpement-a-changer"
)

# Nom de l'application
NOM_APPLICATION = "Restaurant Universitaire UAC"

# Configuration du premier administrateur
ADMIN_NOM = os.getenv("ADMIN_NOM", "Administrateur")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")
