"""
Gestionnaires d'erreurs globaux pour l'API
Permet de renvoyer des réponses d'erreur standardisées en JSON
"""
from flask import jsonify
from werkzeug.exceptions import HTTPException
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

def register_error_handlers(app):
    """
    Enregistre tous les gestionnaires d'erreurs personnalisés

    Args:
        app: instance Flask
    """

    @app.errorhandler(ValidationError)
    def handle_validation_error(error):
        """Gestion des erreurs de validation Marshmallow"""
        return jsonify({
            'error': 'Erreur de validation',
            'message': error.messages
        }), 400

    @app.errorhandler(IntegrityError)
    def handle_integrity_error(error):
        """Gestion des erreurs d'intégrité de la base de données"""
        return jsonify({
            'error': 'Erreur de base de données',
            'message': 'Cette ressource existe déjà ou viole une contrainte'
        }), 409

    @app.errorhandler(HTTPException)
    def handle_http_exception(error):
        """Gestion des exceptions HTTP standard"""
        return jsonify({
            'error': error.name,
            'message': error.description
        }), error.code

    @app.errorhandler(404)
    def handle_not_found(error):
        """Gestion des erreurs 404"""
        return jsonify({
            'error': 'Ressource non trouvée',
            'message': 'La ressource demandée n\'existe pas'
        }), 404

    @app.errorhandler(500)
    def handle_internal_error(error):
        """Gestion des erreurs serveur 500"""
        return jsonify({
            'error': 'Erreur serveur',
            'message': 'Une erreur interne s\'est produite'
        }), 500

    @app.errorhandler(Exception)
    def handle_unexpected_error(error):
        """Gestion des erreurs non prévues"""
        app.logger.error(f'Erreur inattendue: {str(error)}')
        return jsonify({
            'error': 'Erreur inattendue',
            'message': 'Une erreur inattendue s\'est produite'
        }), 500
