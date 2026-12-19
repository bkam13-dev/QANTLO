# QANTLO — Backend API

API REST de **QANTLO**, une plateforme de gestion de stock avec prévision de réapprovisionnement. Ce dépôt contient exclusivement le code source du backend (le frontend fera l'objet d'un dépôt séparé).

![Statut](https://img.shields.io/badge/statut-en%20d%C3%A9veloppement-orange)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-REST%20Framework-092E20?logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Base%20de%20donn%C3%A9es-4169E1?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Configuration%20%C3%A0%20venir-2496ED?logo=docker&logoColor=white)



## Fonctionnalités

- **Gestion de stock** : suivi des produits, des entrées/sorties et des niveaux de stock.
- **Prévision de réapprovisionnement** : calcul et anticipation des besoins de réapprovisionnement.
- **Authentification sécurisée** :
  - Authentification sans état (*stateless*) avec **JWT** (`SimpleJWT`).
  - Stockage des tokens dans des **cookies `HttpOnly`** (protection contre les attaques XSS).
  - Connexion sociale et gestion de comptes via `django-allauth` et `dj-rest-auth`.
- **Contrôle d'accès basé sur les rôles (RBAC)** : permissions granulaires selon le rôle de l'utilisateur.
- **Configuration par environnement** : paramètres découpés en modules (`base.py`, `dev.py`, `prod.py`) et chargés via variables d'environnement (`python-dotenv`).



## Stack technique

- **Langage** : Python
- **Framework** : Django & Django REST Framework (DRF)
- **Base de données** : PostgreSQL
- **Authentification** : `dj-rest-auth`, `django-allauth`, `SimpleJWT`
- **Outils & Conteneurisation** : Git, Postman, Docker



## Architecture du projet

```text
QANTLO/
├── core/
│   ├── settings/
│   │   ├── base.py       # Paramètres communs
│   │   ├── dev.py        # Environnement de développement
│   │   └── prod.py       # Environnement de production
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── products/          
│   ├── users/             
│   └── authentication    
|   └── inventory 
|   └── orders  
├── .env.example          # exemple de variables d'environnement
|── docs
├── manage.py
└── requirements.txt


Installation et lancement (local)
Prérequis
Python 3.14.8
PostgreSQL installé et en cours d'exécution
Git
1. Cloner le dépôt
git clone https://github.com/bkam13-dev/QANTLO.git
cd QANTLO
2. Créer et activer l'environnement virtuel
python -m venv venv

# Sur Linux / macOS
source venv/bin/activate

# Sur Windows (PowerShell)
venv\Scripts\Activate.ps1
3. Installer les dépendances
pip install -r requirements.txt
4. Configurer les variables d'environnement

Copie le fichier d'exemple et renseigne tes propres valeurs (identifiants PostgreSQL, clé secrète Django, etc.) :

cp .env.example .env
5. Appliquer les migrations et lancer le serveur
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

L'API sera accessible à l'adresse : http://127.0.0.1:8000/



Documentation de l'API


## Aperçu de l'API

### Documentation interactive (Swagger UI)
![Swagger UI - Vue d'ensemble](docs/screenshots/swagger-overview.png)

### Exemple de réponse (`GET /api/stock_movements/`)
![Réponse JSON](docs/screenshots/swagger-auth-response.png)


Auteur

Développé par bkam13-dev — www.linkedin.com/in/ange-michaël-boni | https://github.com/bkam13-dev