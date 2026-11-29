
# Restaurant Universitaire UAC

## 1. Présentation du projet

**Restaurant Universitaire UAC** est une application web développée dans le cadre du cours de Conception Web 1.

Elle permet aux étudiants, enseignants et invités de consulter les menus du restaurant universitaire et de commander des plats en fonction de leur disponibilité.

L'application dispose également d'un espace d'administration permettant de gérer les plats proposés.

## 2. Fonctionnalités principales

### Utilisateurs
- Consulter les menus disponibles du lundi au vendredi.
- Afficher les détails d'un plat.
- Créer un compte et se connecter.
- Commander un plat après authentification.
- Consulter les informations relatives aux plats et à leur disponibilité.

### Administrateur
- Accéder à un espace d'administration sécurisé.
- Ajouter un plat.
- Modifier les informations d'un plat.
- Supprimer un plat lorsqu'aucune commande ne lui est associée.
- Consulter les plats enregistrés.

### Règles de gestion
- La quantité commandée ne doit pas dépasser le stock disponible.
- Les commandes de déjeuner sont arrêtées à 10 h 00.
- Les commandes des autres catégories sont arrêtées à 18 h 00.
- Un utilisateur doit être connecté pour effectuer une commande.
- Seul l'administrateur peut gérer les plats.

## 3. Technologies utilisées

- **Python** : langage de programmation.
- **FastAPI** : framework backend.
- **SQLModel** : gestion des modèles et de la base de données.
- **SQLite** : base de données en développement.
- **PostgreSQL** : base de données prévue pour le déploiement avec Docker.
- **Jinja2** : génération des pages HTML.
- **HTML5 / CSS3** : structure et présentation.
- **JavaScript** : interactions côté client.
- **Pytest** : tests automatisés.

## 4. Structure du projet

```text
RestaurantU/
│
├── app/
│   ├── routers/
│   │   ├── auth.py
│   │   └── pages.py
│   │
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   │
│   ├── templates/
│   ├── config.py
│   ├── database.py
│   ├── demo.py
│   ├── donnees.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── securite.py
│   └── services.py
│
├── maquettes/
├── captures/
├── tests/
│
├── .env.example
├── .gitignore
├── compose.yaml
├── Dockerfile
├── requirements.txt
├── CONCEPTION.md
└── README.md
```

## 5. Installation et lancement sans Docker

### Prérequis

- Python 3.11 ou une version compatible avec les dépendances du projet.
- Git (facultatif).

### Étape 1 : accéder au projet

```bash
cd RestaurantU
```

### Étape 2 : créer un environnement virtuel

```bash
py -m venv .venv
```

### Étape 3 : activer l'environnement virtuel

Sous Windows PowerShell :

```powershell
.venv\Scripts\Activate.ps1
```

### Étape 4 : installer les dépendances

```bash
pip install -r requirements.txt
```

### Étape 5 : configurer les variables d'environnement

Copier le fichier d'exemple :

```powershell
copy .env.example .env
```

Modifier ensuite le fichier `.env` avec les paramètres nécessaires, notamment la clé secrète et les informations du compte administrateur.

Ne jamais publier le fichier `.env` sur GitHub.

### Étape 6 : démarrer l'application

```bash
python -m uvicorn app.main:app --reload
```

### Étape 7 : accéder à l'application

Ouvrir le navigateur à l'adresse :

http://127.0.0.1:8000

## 6. Lancement avec Docker

Docker et Docker Compose permettent de lancer l'application avec les services configurés dans `compose.yaml`.

Commande de lancement :

```bash
docker compose up --build
```

Pour arrêter les conteneurs :

```bash
docker compose down
```

**Remarque :** le fonctionnement avec PostgreSQL doit être vérifié sur l'environnement de déploiement avant de considérer cette procédure comme validée.

## 7. Compte administrateur de démonstration

Le compte administrateur est configuré à partir des variables d'environnement suivantes :

- **Nom :** `ADMIN_NOM`
- **Adresse e-mail :** `ADMIN_EMAIL`
- **Mot de passe :** `ADMIN_PASSWORD`

Pour la démonstration, renseigner les identifiants du compte administrateur configuré localement.

## 8. Exécution des tests

Pour lancer les tests automatisés :

```bash
pytest
```

Les tests doivent notamment vérifier les règles de gestion des commandes, en particulier la disponibilité du stock et les heures limites de commande.

## 9. Limites et améliorations possibles

- Ajouter un historique détaillé des commandes pour chaque utilisateur.
- Améliorer les possibilités de recherche et de filtrage des plats.
- Compléter et renforcer les tests automatisés.
- Finaliser et vérifier le déploiement avec PostgreSQL et Docker.
- Étendre les fonctionnalités de l'API REST.

## 10. Déclaration d'utilisation de l'intelligence artificielle

L'intelligence artificielle (ChatGPT) a été utilisée comme outil d'accompagnement pour comprendre certaines notions, obtenir des explications techniques, structurer le projet et faciliter la résolution de difficultés rencontrées pendant le développement.

Les choix de conception, les modifications et les vérifications du projet ont été réalisés et suivis par l'étudiant.

---

**Projet réalisé dans le cadre du cours de Conception Web 1**

**Université Adventiste Cosendai (UAC)**  
**Faculté de Gestion et d'Informatique (FAGI)**