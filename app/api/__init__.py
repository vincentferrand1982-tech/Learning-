"""
Package API - Blueprint principal
"""
from flask import Blueprint

# Créer le blueprint API
api_bp = Blueprint('api', __name__)

# Importer les routes (à la fin pour éviter les imports circulaires)
from app.api import auth_routes, product_routes, health_routes
