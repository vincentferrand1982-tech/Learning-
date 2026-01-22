"""
Routes CRUD pour les produits
Démontre les opérations REST complètes: GET, POST, PUT, DELETE
"""
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.api import api_bp
from app import db
from app.models.product import Product
from app.schemas.product_schema import ProductCreateSchema, ProductUpdateSchema, ProductResponseSchema
from app.utils.decorators import validate_json

@api_bp.route('/products', methods=['GET'])
def get_products():
    """
    Récupérer tous les produits avec pagination et filtres
    ---
    tags:
      - Products
    parameters:
      - name: page
        in: query
        type: integer
        default: 1
        description: Numéro de page
      - name: per_page
        in: query
        type: integer
        default: 10
        description: Nombre d'éléments par page
      - name: category
        in: query
        type: string
        description: Filtrer par catégorie
      - name: min_price
        in: query
        type: number
        description: Prix minimum
      - name: max_price
        in: query
        type: number
        description: Prix maximum
    responses:
      200:
        description: Liste des produits
    """
    # Paramètres de pagination
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    # Construire la requête avec filtres
    query = Product.query

    # Filtrer par catégorie
    category = request.args.get('category')
    if category:
        query = query.filter_by(category=category)

    # Filtrer par prix
    min_price = request.args.get('min_price', type=float)
    if min_price is not None:
        query = query.filter(Product.price >= min_price)

    max_price = request.args.get('max_price', type=float)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    # Paginer les résultats
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)

    # Sérialiser les résultats
    schema = ProductResponseSchema(many=True)
    products = schema.dump(pagination.items)

    return jsonify({
        'products': products,
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': pagination.total,
            'pages': pagination.pages,
            'has_next': pagination.has_next,
            'has_prev': pagination.has_prev
        }
    }), 200

@api_bp.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """
    Récupérer un produit spécifique par ID
    ---
    tags:
      - Products
    parameters:
      - name: product_id
        in: path
        type: integer
        required: true
        description: ID du produit
    responses:
      200:
        description: Détails du produit
      404:
        description: Produit non trouvé
    """
    product = Product.query.get(product_id)

    if not product:
        return jsonify({
            'error': 'Non trouvé',
            'message': 'Produit non trouvé'
        }), 404

    schema = ProductResponseSchema()
    return jsonify(schema.dump(product)), 200

@api_bp.route('/products', methods=['POST'])
@jwt_required()
@validate_json(ProductCreateSchema())
def create_product():
    """
    Créer un nouveau produit (authentification requise)
    ---
    tags:
      - Products
    security:
      - JWT: []
    parameters:
      - in: body
        name: body
        required: true
        schema:
          properties:
            name:
              type: string
              example: Ordinateur portable
            description:
              type: string
              example: PC portable haute performance
            price:
              type: number
              example: 999.99
            stock:
              type: integer
              example: 10
            category:
              type: string
              example: Électronique
    responses:
      201:
        description: Produit créé avec succès
      401:
        description: Non authentifié
    """
    current_user_id = get_jwt_identity()
    data = request.validated_data

    # Créer le produit
    product = Product(
        name=data['name'],
        description=data.get('description'),
        price=data['price'],
        stock=data.get('stock', 0),
        category=data.get('category'),
        user_id=current_user_id
    )

    db.session.add(product)
    db.session.commit()

    schema = ProductResponseSchema()
    return jsonify({
        'message': 'Produit créé avec succès',
        'product': schema.dump(product)
    }), 201

@api_bp.route('/products/<int:product_id>', methods=['PUT'])
@jwt_required()
@validate_json(ProductUpdateSchema())
def update_product(product_id):
    """
    Mettre à jour un produit (authentification requise)
    ---
    tags:
      - Products
    security:
      - JWT: []
    parameters:
      - name: product_id
        in: path
        type: integer
        required: true
        description: ID du produit
      - in: body
        name: body
        schema:
          properties:
            name:
              type: string
            description:
              type: string
            price:
              type: number
            stock:
              type: integer
            category:
              type: string
    responses:
      200:
        description: Produit mis à jour
      403:
        description: Non autorisé
      404:
        description: Produit non trouvé
    """
    current_user_id = get_jwt_identity()
    product = Product.query.get(product_id)

    if not product:
        return jsonify({
            'error': 'Non trouvé',
            'message': 'Produit non trouvé'
        }), 404

    # Vérifier que l'utilisateur est le créateur du produit
    if product.user_id != current_user_id:
        return jsonify({
            'error': 'Interdit',
            'message': 'Vous n\'êtes pas autorisé à modifier ce produit'
        }), 403

    # Mettre à jour les champs fournis
    data = request.validated_data
    for key, value in data.items():
        setattr(product, key, value)

    db.session.commit()

    schema = ProductResponseSchema()
    return jsonify({
        'message': 'Produit mis à jour avec succès',
        'product': schema.dump(product)
    }), 200

@api_bp.route('/products/<int:product_id>', methods=['DELETE'])
@jwt_required()
def delete_product(product_id):
    """
    Supprimer un produit (authentification requise)
    ---
    tags:
      - Products
    security:
      - JWT: []
    parameters:
      - name: product_id
        in: path
        type: integer
        required: true
        description: ID du produit
    responses:
      200:
        description: Produit supprimé
      403:
        description: Non autorisé
      404:
        description: Produit non trouvé
    """
    current_user_id = get_jwt_identity()
    product = Product.query.get(product_id)

    if not product:
        return jsonify({
            'error': 'Non trouvé',
            'message': 'Produit non trouvé'
        }), 404

    # Vérifier que l'utilisateur est le créateur du produit
    if product.user_id != current_user_id:
        return jsonify({
            'error': 'Interdit',
            'message': 'Vous n\'êtes pas autorisé à supprimer ce produit'
        }), 403

    db.session.delete(product)
    db.session.commit()

    return jsonify({
        'message': 'Produit supprimé avec succès'
    }), 200
