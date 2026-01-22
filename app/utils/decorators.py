"""
Décorateurs personnalisés pour l'API
"""
from functools import wraps
from flask import request, jsonify
from marshmallow import ValidationError

def validate_json(schema):
    """
    Décorateur pour valider le JSON entrant avec un schéma Marshmallow

    Args:
        schema: instance du schéma Marshmallow

    Usage:
        @validate_json(ProductCreateSchema())
        def create_product():
            data = request.validated_data
            ...
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not request.is_json:
                return jsonify({
                    'error': 'Format invalide',
                    'message': 'Le contenu doit être en JSON'
                }), 400

            try:
                # Valider et charger les données
                data = schema.load(request.get_json())
                # Stocker les données validées dans request pour y accéder dans la vue
                request.validated_data = data
            except ValidationError as err:
                return jsonify({
                    'error': 'Erreur de validation',
                    'message': err.messages
                }), 400

            return f(*args, **kwargs)
        return decorated_function
    return decorator
