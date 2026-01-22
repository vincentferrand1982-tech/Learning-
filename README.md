# Apprentissage du Design d'API avec Flask 🚀

Ce projet est un guide complet pour apprendre à concevoir et développer des API RESTful professionnelles avec Python Flask.

## 📚 Table des matières

1. [Vue d'ensemble](#vue-densemble)
2. [Architecture du projet](#architecture-du-projet)
3. [Concepts clés](#concepts-clés)
4. [Installation](#installation)
5. [Utilisation](#utilisation)
6. [Exemples d'API](#exemples-dapi)
7. [Bonnes pratiques](#bonnes-pratiques)

## Vue d'ensemble

Cette API démontre les concepts essentiels du design d'API REST :

- ✅ **Architecture REST** : Utilisation correcte des méthodes HTTP (GET, POST, PUT, DELETE)
- ✅ **Authentification JWT** : Sécurisation des endpoints avec JSON Web Tokens
- ✅ **Validation des données** : Schémas Marshmallow pour valider les entrées
- ✅ **Gestion d'erreurs** : Réponses d'erreur standardisées et informatives
- ✅ **Documentation Swagger** : Documentation interactive auto-générée
- ✅ **Pagination & Filtres** : Gestion efficace de grandes collections de données
- ✅ **Base de données** : ORM SQLAlchemy avec migrations
- ✅ **Factory Pattern** : Architecture modulaire et testable

## Architecture du projet

```
Learning-/
├── app/
│   ├── __init__.py           # Factory de l'application Flask
│   ├── api/                  # Routes API (endpoints)
│   │   ├── __init__.py       # Blueprint API
│   │   ├── auth_routes.py    # Authentification (register, login)
│   │   ├── product_routes.py # CRUD produits
│   │   └── health_routes.py  # Endpoints de santé
│   ├── models/               # Modèles de données (ORM)
│   │   ├── user.py           # Modèle utilisateur
│   │   └── product.py        # Modèle produit
│   ├── schemas/              # Validation avec Marshmallow
│   │   ├── user_schema.py    # Schémas de validation utilisateur
│   │   └── product_schema.py # Schémas de validation produit
│   └── utils/                # Utilitaires
│       ├── decorators.py     # Décorateurs personnalisés
│       └── error_handlers.py # Gestionnaires d'erreurs
├── tests/                    # Tests unitaires
├── config.py                 # Configuration (dev, prod, test)
├── run.py                    # Point d'entrée de l'application
├── requirements.txt          # Dépendances Python
└── .env.example              # Variables d'environnement (template)
```

## Concepts clés

### 1. Architecture REST

REST (Representational State Transfer) est un style architectural pour les APIs :

| Méthode HTTP | Action | Exemple |
|--------------|--------|---------|
| GET | Lire des ressources | `GET /api/products` |
| POST | Créer une ressource | `POST /api/products` |
| PUT | Mettre à jour une ressource | `PUT /api/products/1` |
| DELETE | Supprimer une ressource | `DELETE /api/products/1` |

**Codes de statut HTTP** :
- `200 OK` : Succès
- `201 Created` : Ressource créée
- `400 Bad Request` : Erreur de validation
- `401 Unauthorized` : Non authentifié
- `403 Forbidden` : Non autorisé
- `404 Not Found` : Ressource introuvable
- `500 Internal Server Error` : Erreur serveur

### 2. Factory Pattern

Le Factory Pattern permet de créer plusieurs instances de l'application (dev, test, prod) :

```python
# app/__init__.py
def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    # Initialiser extensions, routes, etc.
    return app
```

**Avantages** :
- Facilite les tests (créer une app de test avec une DB séparée)
- Permet différentes configurations
- Architecture modulaire

### 3. Blueprints

Les Blueprints organisent les routes en modules :

```python
# app/api/__init__.py
api_bp = Blueprint('api', __name__)

# Utilisation dans run.py
app.register_blueprint(api_bp, url_prefix='/api')
```

### 4. Validation avec Marshmallow

Marshmallow valide et sérialise les données :

```python
class ProductCreateSchema(Schema):
    name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    price = fields.Float(required=True, validate=validate.Range(min=0))
```

### 5. Authentification JWT

JWT (JSON Web Token) sécurise l'API sans sessions serveur :

1. L'utilisateur se connecte → reçoit un token
2. Chaque requête authentifiée inclut le token dans l'en-tête :
   ```
   Authorization: Bearer <token>
   ```
3. Le serveur vérifie le token avant d'autoriser l'accès

### 6. ORM SQLAlchemy

L'ORM (Object-Relational Mapping) manipule la base de données avec des objets Python :

```python
# Créer
product = Product(name="Laptop", price=999.99)
db.session.add(product)
db.session.commit()

# Lire
product = Product.query.get(1)

# Mettre à jour
product.price = 899.99
db.session.commit()

# Supprimer
db.session.delete(product)
db.session.commit()
```

## Installation

### Prérequis
- Python 3.8+
- pip

### Étapes

1. **Cloner le projet** :
```bash
git clone <votre-repo>
cd Learning-
```

2. **Créer un environnement virtuel** :
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

3. **Installer les dépendances** :
```bash
pip install -r requirements.txt
```

4. **Configurer les variables d'environnement** :
```bash
cp .env.example .env
# Éditer .env avec vos propres valeurs
```

5. **Initialiser la base de données** :
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

## Utilisation

### Lancer le serveur de développement

```bash
python run.py
```

L'API sera accessible sur `http://localhost:5000`

### Accéder à la documentation Swagger

Ouvrez votre navigateur et allez sur : `http://localhost:5000/apidocs`

## Exemples d'API

### 1. Inscription d'un utilisateur

**Requête** :
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "motdepasse123"
  }'
```

**Réponse** :
```json
{
  "message": "Utilisateur créé avec succès",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "created_at": "2024-01-22T10:00:00"
  }
}
```

### 2. Connexion

**Requête** :
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "motdepasse123"
  }'
```

**Réponse** :
```json
{
  "message": "Connexion réussie",
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### 3. Créer un produit (authentification requise)

**Requête** :
```bash
curl -X POST http://localhost:5000/api/products \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <votre_token>" \
  -d '{
    "name": "Ordinateur portable",
    "description": "PC haute performance",
    "price": 999.99,
    "stock": 10,
    "category": "Électronique"
  }'
```

### 4. Récupérer tous les produits avec filtres

**Requête** :
```bash
curl -X GET "http://localhost:5000/api/products?category=Électronique&min_price=500&page=1&per_page=10"
```

### 5. Mettre à jour un produit

**Requête** :
```bash
curl -X PUT http://localhost:5000/api/products/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <votre_token>" \
  -d '{
    "price": 899.99,
    "stock": 8
  }'
```

### 6. Supprimer un produit

**Requête** :
```bash
curl -X DELETE http://localhost:5000/api/products/1 \
  -H "Authorization: Bearer <votre_token>"
```

## Bonnes pratiques

### 1. **Versionner votre API**
```python
api_bp = Blueprint('api', __name__, url_prefix='/api/v1')
```

### 2. **Toujours valider les entrées**
Utilisez des schémas Marshmallow pour chaque endpoint qui accepte des données.

### 3. **Gérer les erreurs de manière cohérente**
Retournez toujours une structure JSON similaire :
```json
{
  "error": "Type d'erreur",
  "message": "Description détaillée"
}
```

### 4. **Utiliser la pagination**
Pour les listes importantes, toujours paginer :
```python
pagination = Product.query.paginate(page=page, per_page=per_page)
```

### 5. **Sécuriser les endpoints sensibles**
Utilisez `@jwt_required()` pour protéger les routes.

### 6. **Logger les erreurs**
```python
app.logger.error(f'Erreur: {str(error)}')
```

### 7. **Ne jamais exposer les mots de passe**
Utilisez `load_only=True` dans les schémas Marshmallow.

### 8. **Utiliser HTTPS en production**
Toujours chiffrer les communications en production.

### 9. **Limiter les taux (Rate Limiting)**
Empêcher les abus en limitant le nombre de requêtes.

### 10. **Documenter votre API**
Utilisez Swagger/OpenAPI pour une documentation interactive.

## Concepts avancés

### Migrations de base de données

```bash
# Créer une migration
flask db migrate -m "Description du changement"

# Appliquer la migration
flask db upgrade

# Annuler la dernière migration
flask db downgrade
```

### Tests unitaires

Créez des tests dans le dossier `tests/` :

```python
def test_create_product(client, auth_token):
    response = client.post('/api/products',
        headers={'Authorization': f'Bearer {auth_token}'},
        json={'name': 'Test', 'price': 99.99})
    assert response.status_code == 201
```

### Décorateurs personnalisés

Le décorateur `@validate_json` valide automatiquement les données :

```python
@api_bp.route('/products', methods=['POST'])
@jwt_required()
@validate_json(ProductCreateSchema())
def create_product():
    data = request.validated_data  # Données déjà validées
    # ...
```

## Ressources supplémentaires

- [Documentation Flask](https://flask.palletsprojects.com/)
- [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/)
- [Flask-JWT-Extended](https://flask-jwt-extended.readthedocs.io/)
- [Marshmallow](https://marshmallow.readthedocs.io/)
- [REST API Best Practices](https://restfulapi.net/)

## Exercices pratiques

Pour approfondir votre apprentissage, essayez d'ajouter :

1. **Une ressource "Commandes"** avec relation User ↔ Order
2. **Upload de fichiers** pour les images de produits
3. **Recherche full-text** dans les produits
4. **Rate limiting** avec Flask-Limiter
5. **Cache** avec Flask-Caching
6. **Tests unitaires** complets
7. **Déploiement** sur Heroku ou AWS

## Licence

Ce projet est à but éducatif. Utilisez-le librement pour apprendre !

---

**Bon apprentissage ! 🎓**
