"""
Routes d'authentification
Gestion de l'inscription, connexion et tokens JWT
"""
from flask import request, jsonify
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity
from app.api import api_bp
from app import db
from app.models.user import User
from app.schemas.user_schema import UserRegistrationSchema, UserLoginSchema, UserResponseSchema
from app.utils.decorators import validate_json

@api_bp.route('/auth/register', methods=['POST'])
@validate_json(UserRegistrationSchema())
def register():
    """
    Inscription d'un nouvel utilisateur
    ---
    tags:
      - Authentication
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            username:
              type: string
              example: john_doe
            email:
              type: string
              example: john@example.com
            password:
              type: string
              example: motdepasse123
    responses:
      201:
        description: Utilisateur créé avec succès
      400:
        description: Erreur de validation
      409:
        description: L'utilisateur existe déjà
    """
    data = request.validated_data

    # Vérifier si l'utilisateur existe déjà
    if User.query.filter_by(username=data['username']).first():
        return jsonify({
            'error': 'Conflit',
            'message': 'Ce nom d\'utilisateur existe déjà'
        }), 409

    if User.query.filter_by(email=data['email']).first():
        return jsonify({
            'error': 'Conflit',
            'message': 'Cet email est déjà utilisé'
        }), 409

    # Créer un nouvel utilisateur
    user = User(
        username=data['username'],
        email=data['email']
    )
    user.set_password(data['password'])

    db.session.add(user)
    db.session.commit()

    # Sérialiser la réponse
    schema = UserResponseSchema()
    return jsonify({
        'message': 'Utilisateur créé avec succès',
        'user': schema.dump(user)
    }), 201

@api_bp.route('/auth/login', methods=['POST'])
@validate_json(UserLoginSchema())
def login():
    """
    Connexion d'un utilisateur
    ---
    tags:
      - Authentication
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            username:
              type: string
              example: john_doe
            password:
              type: string
              example: motdepasse123
    responses:
      200:
        description: Connexion réussie
      401:
        description: Identifiants invalides
    """
    data = request.validated_data

    # Chercher l'utilisateur
    user = User.query.filter_by(username=data['username']).first()

    if not user or not user.check_password(data['password']):
        return jsonify({
            'error': 'Non autorisé',
            'message': 'Nom d\'utilisateur ou mot de passe incorrect'
        }), 401

    # Créer les tokens JWT
    access_token = create_access_token(identity=user.id)
    refresh_token = create_refresh_token(identity=user.id)

    return jsonify({
        'message': 'Connexion réussie',
        'access_token': access_token,
        'refresh_token': refresh_token,
        'user': user.to_dict()
    }), 200

@api_bp.route('/auth/refresh', methods=['POST'])
@jwt_required(refresh=True)
def refresh():
    """
    Rafraîchir le token d'accès
    ---
    tags:
      - Authentication
    security:
      - JWT: []
    responses:
      200:
        description: Token rafraîchi avec succès
    """
    current_user_id = get_jwt_identity()
    access_token = create_access_token(identity=current_user_id)

    return jsonify({
        'access_token': access_token
    }), 200

@api_bp.route('/auth/me', methods=['GET'])
@jwt_required()
def get_current_user():
    """
    Récupérer les informations de l'utilisateur connecté
    ---
    tags:
      - Authentication
    security:
      - JWT: []
    responses:
      200:
        description: Informations de l'utilisateur
      404:
        description: Utilisateur non trouvé
    """
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)

    if not user:
        return jsonify({
            'error': 'Non trouvé',
            'message': 'Utilisateur non trouvé'
        }), 404

    return jsonify(user.to_dict(include_email=True)), 200
