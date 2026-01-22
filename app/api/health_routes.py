"""
Routes de santé de l'API
"""
from flask import jsonify
from app.api import api_bp

@api_bp.route('/health', methods=['GET'])
def health_check():
    """
    Vérification de l'état de l'API
    ---
    tags:
      - Health
    responses:
      200:
        description: L'API fonctionne correctement
        schema:
          properties:
            status:
              type: string
              example: healthy
            message:
              type: string
              example: API Flask fonctionne correctement
    """
    return jsonify({
        'status': 'healthy',
        'message': 'API Flask fonctionne correctement'
    }), 200

@api_bp.route('/', methods=['GET'])
def api_info():
    """
    Informations sur l'API
    ---
    tags:
      - Health
    responses:
      200:
        description: Informations de l'API
    """
    return jsonify({
        'name': 'API Flask - Apprentissage',
        'version': '1.0.0',
        'description': 'API RESTful pour apprendre le design d\'API avec Flask',
        'endpoints': {
            'auth': '/api/auth',
            'products': '/api/products',
            'documentation': '/apidocs'
        }
    }), 200
