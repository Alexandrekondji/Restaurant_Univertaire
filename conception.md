# CONCEPTION DU PROJET RESTAURANT UAC

## 1. Présentation du projet

RestaurantU est une application web destinée à faciliter la gestion du restaurant universitaire de l'Université Adventiste Cosendai (UAC).

Elle permet aux étudiants, enseignants et invités de consulter les plats proposés, de passer des commandes et de connaître les disponibilités. Un espace d'administration permet au responsable de gérer les plats du restaurant.

## 2. Profils des utilisateurs

### 2.1. Étudiant
- Consulter les menus de la semaine.
- Consulter les détails et les prix des plats.
- Créer un compte et se connecter.
- Passer une commande selon le stock disponible.

### 2.2. Enseignant ou invité
- Consulter les plats disponibles.
- Créer un compte et se connecter.
- Passer une commande avant l'heure limite.

### 2.3. Administrateur
- Accéder au panneau d'administration.
- Ajouter un plat.
- Modifier les informations d'un plat.
- Supprimer un plat.
- Consulter les stocks disponibles.

## 3. Récits utilisateurs

1. En tant qu'étudiant, je veux consulter les menus de la semaine afin de choisir mon repas.
2. En tant qu'utilisateur, je veux consulter le détail d'un plat afin de connaître son prix et sa description.
3. En tant qu'étudiant, je veux créer un compte afin d'accéder au service de commande.
4. En tant qu'utilisateur connecté, je veux commander un plat afin de réserver mon repas.
5. En tant qu'utilisateur, je veux connaître le stock disponible afin de savoir si je peux commander.
6. En tant qu'administrateur, je veux ajouter un plat afin de proposer de nouveaux repas.
7. En tant qu'administrateur, je veux modifier un plat afin d'actualiser ses informations.
8. En tant qu'administrateur, je veux supprimer un plat afin de retirer les repas qui ne sont plus proposés.

## 4. Règles de gestion

- Une commande nécessite une authentification.
- La quantité commandée ne doit pas dépasser le stock disponible.
- Le stock diminue après validation d'une commande.
- Les commandes de la catégorie déjeuner sont fermées à partir de 10h00.
- Les commandes de la catégorie autre sont fermées à partir de 18h00.
- Seul l'administrateur peut gérer les plats.
- Un plat ayant déjà des commandes ne peut pas être supprimé afin de préserver l'historique.

## 5. Arborescence des pages

| Adresse | Description |
|---|---|
| `/` | Page d'accueil et liste des menus |
| `/plats/{jour}/{plat_id}` | Détail d'un plat |
| `/connexion` | Connexion |
| `/inscription` | Création d'un compte |
| `/deconnexion` | Déconnexion |
| `/admin` | Panneau d'administration |
| `/admin/plats/ajouter` | Formulaire d'ajout |
| `/admin/plats/modifier/{plat_id}` | Formulaire de modification |
| `/admin/plats/supprimer/{plat_id}` | Suppression d'un plat |
| `/api/sante` | Vérification de l'état de l'application |

## 6. Modèle de données

### Table Utilisateur
- id : clé primaire
- nom : nom de l'utilisateur
- email : adresse électronique unique
- mot_de_passe_hash : mot de passe haché
- role : rôle de l'utilisateur

### Table Plat
- id : clé primaire
- nom : nom du plat
- description : description du plat
- jour : jour de disponibilité
- prix : prix du plat
- stock : quantité disponible
- categorie : catégorie du plat

### Table Commande
- id : clé primaire
- plat_id : clé étrangère vers Plat
- utilisateur_id : clé étrangère vers Utilisateur
- nom_client : nom du client
- email : adresse électronique
- quantite : quantité commandée
- cree_le : date et heure de la commande

## 7. Technologies utilisées

- Python
- FastAPI
- SQLModel
- SQLite
- PostgreSQL
- HTML5
- CSS3
- JavaScript
- Jinja2
- Docker

## 8. Organisation du projet

Le projet est organisé en plusieurs parties :
- `app/` : application principale.
- `app/routers/` : routes de l'application.
- `app/templates/` : pages HTML.
- `app/static/` : fichiers CSS et JavaScript.
- `tests/` : tests automatisés.
- `maquettes/` : maquettes des interfaces.
- `captures/` : captures d'écran de l'application.
