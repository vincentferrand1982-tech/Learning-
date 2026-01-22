"""
Factory pattern pour créer l'application Flask
Cette approche permet de créer plusieurs instances de l'app pour différents environnements
"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flasgger import Swagger
from config import config

# Initialisation des extensions (sans les lier à l'app)
db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app(config_name='default'):
    """
    Application Factory Pattern

    Args:
        config_name: nom de la configuration à utiliser

    Returns:
        app: instance Flask configurée
    """
    app = Flask(__name__)

    # Charger la configuration
    app.config.from_object(config[config_name])

    # Initialiser les extensions avec l'app
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    CORS(app)
    Swagger(app)

    # Enregistrer les blueprints (routes)
    from app.api import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')

    # Gestionnaire d'erreurs global
    from app.utils.error_handlers import register_error_handlers
    register_error_handlers(app)

    return app
