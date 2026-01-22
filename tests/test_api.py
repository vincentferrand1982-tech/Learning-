"""
Tests d'exemple pour l'API
Pour exécuter: pytest
"""
import pytest
from app import create_app, db
from app.models.user import User
from app.models.product import Product

@pytest.fixture
def app():
    """Créer une application de test"""
    app = create_app('testing')

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """Client de test Flask"""
    return app.test_client()

@pytest.fixture
def auth_token(client):
    """Créer un utilisateur et retourner son token"""
    # Créer un utilisateur
    client.post('/api/auth/register', json={
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'password123'
    })

    # Se connecter
    response = client.post('/api/auth/login', json={
        'username': 'testuser',
        'password': 'password123'
    })

    return response.json['access_token']

# Tests d'authentification

def test_register_user(client):
    """Test d'inscription d'un utilisateur"""
    response = client.post('/api/auth/register', json={
        'username': 'newuser',
        'email': 'new@example.com',
        'password': 'secure123'
    })

    assert response.status_code == 201
    assert 'user' in response.json
    assert response.json['user']['username'] == 'newuser'

def test_register_duplicate_username(client):
    """Test: impossible de créer deux utilisateurs avec le même nom"""
    client.post('/api/auth/register', json={
        'username': 'duplicate',
        'email': 'user1@example.com',
        'password': 'pass123'
    })

    response = client.post('/api/auth/register', json={
        'username': 'duplicate',
        'email': 'user2@example.com',
        'password': 'pass456'
    })

    assert response.status_code == 409

def test_login_success(client):
    """Test de connexion réussie"""
    # Créer un utilisateur
    client.post('/api/auth/register', json={
        'username': 'logintest',
        'email': 'login@example.com',
        'password': 'testpass'
    })

    # Se connecter
    response = client.post('/api/auth/login', json={
        'username': 'logintest',
        'password': 'testpass'
    })

    assert response.status_code == 200
    assert 'access_token' in response.json

def test_login_invalid_password(client):
    """Test de connexion avec mauvais mot de passe"""
    client.post('/api/auth/register', json={
        'username': 'user',
        'email': 'user@example.com',
        'password': 'correct'
    })

    response = client.post('/api/auth/login', json={
        'username': 'user',
        'password': 'wrong'
    })

    assert response.status_code == 401

# Tests des produits

def test_create_product(client, auth_token):
    """Test de création d'un produit"""
    response = client.post('/api/products',
        headers={'Authorization': f'Bearer {auth_token}'},
        json={
            'name': 'Test Product',
            'description': 'A test product',
            'price': 99.99,
            'stock': 10,
            'category': 'Test'
        }
    )

    assert response.status_code == 201
    assert response.json['product']['name'] == 'Test Product'

def test_create_product_without_auth(client):
    """Test: impossible de créer un produit sans authentification"""
    response = client.post('/api/products', json={
        'name': 'Unauthorized Product',
        'price': 50.0
    })

    assert response.status_code == 401

def test_get_products(client):
    """Test de récupération de la liste des produits"""
    response = client.get('/api/products')

    assert response.status_code == 200
    assert 'products' in response.json
    assert 'pagination' in response.json

def test_get_product_by_id(client, auth_token):
    """Test de récupération d'un produit spécifique"""
    # Créer un produit
    create_response = client.post('/api/products',
        headers={'Authorization': f'Bearer {auth_token}'},
        json={'name': 'Single Product', 'price': 19.99}
    )
    product_id = create_response.json['product']['id']

    # Récupérer le produit
    response = client.get(f'/api/products/{product_id}')

    assert response.status_code == 200
    assert response.json['name'] == 'Single Product'

def test_update_product(client, auth_token):
    """Test de mise à jour d'un produit"""
    # Créer un produit
    create_response = client.post('/api/products',
        headers={'Authorization': f'Bearer {auth_token}'},
        json={'name': 'Original Name', 'price': 100.0}
    )
    product_id = create_response.json['product']['id']

    # Mettre à jour le produit
    response = client.put(f'/api/products/{product_id}',
        headers={'Authorization': f'Bearer {auth_token}'},
        json={'name': 'Updated Name', 'price': 150.0}
    )

    assert response.status_code == 200
    assert response.json['product']['name'] == 'Updated Name'
    assert response.json['product']['price'] == 150.0

def test_delete_product(client, auth_token):
    """Test de suppression d'un produit"""
    # Créer un produit
    create_response = client.post('/api/products',
        headers={'Authorization': f'Bearer {auth_token}'},
        json={'name': 'To Delete', 'price': 50.0}
    )
    product_id = create_response.json['product']['id']

    # Supprimer le produit
    response = client.delete(f'/api/products/{product_id}',
        headers={'Authorization': f'Bearer {auth_token}'}
    )

    assert response.status_code == 200

    # Vérifier que le produit n'existe plus
    get_response = client.get(f'/api/products/{product_id}')
    assert get_response.status_code == 404

def test_product_validation(client, auth_token):
    """Test de validation des données du produit"""
    # Prix négatif devrait échouer
    response = client.post('/api/products',
        headers={'Authorization': f'Bearer {auth_token}'},
        json={'name': 'Invalid', 'price': -10.0}
    )

    assert response.status_code == 400

    # Nom manquant devrait échouer
    response = client.post('/api/products',
        headers={'Authorization': f'Bearer {auth_token}'},
        json={'price': 50.0}
    )

    assert response.status_code == 400

# Tests de santé

def test_health_check(client):
    """Test de l'endpoint de santé"""
    response = client.get('/api/health')

    assert response.status_code == 200
    assert response.json['status'] == 'healthy'

def test_api_info(client):
    """Test de l'endpoint d'information de l'API"""
    response = client.get('/api/')

    assert response.status_code == 200
    assert 'name' in response.json
    assert 'version' in response.json
