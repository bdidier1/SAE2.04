# Cablissimo : boutique en ligne de câbles

Un site de vente de câbles (HDMI, USB-C, Ethernet…) avec un espace client pour commander et un espace administrateur pour gérer le catalogue, les stocks et les commandes.

Projet de 1<sup>re</sup> année de BUT Informatique (SAÉ 2.04, mars – mai 2025), réalisé en équipe de 4.

| Le catalogue (client) | La gestion des articles et des stocks (administrateur) |
| :---: | :---: |
| ![Catalogue](docs/cables-catalogue.webp) | ![Gestion des articles](docs/cables-admin.webp) |
| **La fiche d'un câble : notes et commentaires** | **Les statistiques par type de câble** |
| ![Notes et commentaires](docs/cables-avis.webp) | ![Statistiques](docs/cables-stats.webp) |

## Fonctionnalités

- Catalogue filtrable par nom, type de prise et prix
- Déclinaisons (longueur, couleur) avec un stock pour chacune, et alerte des ruptures
- Panier, commandes, adresses de livraison et liste d'envies
- Notes et commentaires des clients, validés par l'administrateur
- Espace administrateur : articles, stocks, expédition des commandes et statistiques

Une application Flask de 14 contrôleurs (76 routes), des pages Jinja2 avec Bootstrap, et une base MySQL de 15 tables conçue avec la méthode Merise. Les requêtes SQL sont écrites à la main et les mots de passe sont hachés.

**Part de Baptiste Didier** : gestion des articles côté administrateur (déclinaisons et stock), suivi et expédition des commandes, notes et commentaires, filtres du catalogue et une partie du script SQL.

## Structure du projet

### 1. Livrable 1
Ce dossier contient les éléments de modélisation de la base de données :

- **MCD_v1.pdf** : Modèle Conceptuel de Données initial
- **MLD_v1.pdf** : Modèle Logique de Données initial
- **sae_sql.sql** : Script SQL initial pour la création et l'alimentation de la base de données
- **livrable1_sae_2_4_bdd-1.ods** : Document tableur contenant les données du projet

### 2. Gestion de Projet
Ce dossier contient la documentation de gestion du projet :

- **Cahier-Des-Charges_Cablissimo.pdf** : Spécifications et exigences du projet
- **Dossier_GestionProjet_11.pdf** : Document principal de gestion de projet (planification, organisation)
- **PAQP_11.pdf** : Plan d'Assurance Qualité Projet
- **Cost_Analysis_G11.pdf** : Analyse des coûts du projet

### 3. Site E-Commerce Cable
Ce dossier contient l'implémentation du site e-commerce en utilisant le framework Flask (Python):

#### Structure du site web :
- **app.py** : Point d'entrée de l'application Flask, gestion des routes principales
- **connexion_db.py** : Connexion à la base de données, à partir des identifiants du fichier `.env`
- **sql_projet.sql** : Script SQL final avec le schéma complet de la base de données
- **flask_run.sh** : Script pour lancer l'application

#### Organisation MVC :
- **controllers/** : Contient les contrôleurs de l'application organisés par fonctionnalité :
  - Partie admin (gestion des articles, commandes, etc.)
  - Partie client (panier, commandes, articles, etc.)
  - Authentication et sécurité

- **templates/** : Contient les vues HTML organisées en dossiers :
  - admin/ : Interface d'administration
  - client/ : Interface utilisateur client
  - auth/ : Pages d'authentification

- **static/** : Ressources statiques (CSS, JavaScript, images)

## Base de données

La base de données du projet a évolué entre le livrable 1 et la version finale. Elle est centrée autour d'une boutique en ligne de câbles avec :

- Gestion des utilisateurs (clients/administrateurs)
- Catalogue de produits (câbles avec différentes caractéristiques)
- Système de commandes et panier
- Déclinaisons des articles (longueur, couleur, type de prise)
- Système de commentaires et notes

## Démarrage de l'application

Python 3 et un serveur MySQL ou MariaDB sont nécessaires. Depuis le dossier `Site E-Commerce Cable` :

1. Installer les dépendances : `pip install -r requirements.txt`
2. Créer une base vide (par exemple `cablissimo`) puis la remplir : `mysql -u root -p cablissimo < sql_projet.sql`
3. Copier `.env.example` en `.env` et y renseigner vos identifiants MySQL
4. Lancer l'application : `flask --debug --app app run`
5. Ouvrir http://127.0.0.1:5000 dans un navigateur

## Comptes de test

| Rôle | Identifiant | Mot de passe |
| :--- | :--- | :--- |
| Administrateur | `admin` | `admin` |
| Client | `client` | `client` |

---

Le détail du projet, avec d'autres captures, est aussi présenté sur mon [portfolio](https://bdidier1.github.io/Portfolio_BUT3/?vue=classique#projets).
