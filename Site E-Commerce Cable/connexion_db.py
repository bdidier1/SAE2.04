"""Connexion à la base MySQL / MariaDB.

Les identifiants sont lus dans les variables d'environnement ou dans un fichier
.env placé à côté de ce fichier (voir .env.example). Aucun mot de passe n'est
écrit dans le code.
"""
import os

import pymysql.cursors
from flask import g

try:
    from dotenv import load_dotenv

    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
except ImportError:
    pass


def get_db():
    if "_database" not in g:
        g._database = pymysql.connect(
            host=os.environ.get("DB_HOST", "localhost"),
            port=int(os.environ.get("DB_PORT", "3306")),
            user=os.environ.get("DB_USER", "root"),
            password=os.environ.get("DB_PASSWORD", ""),
            database=os.environ.get("DB_NAME", "cablissimo"),
            charset="utf8mb4",
            cursorclass=pymysql.cursors.DictCursor,
        )
    return g._database
