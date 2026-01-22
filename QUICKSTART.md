# Démarrage rapide ⚡

## Installation en 5 minutes

```bash
# 1. Créer et activer l'environnement virtuel
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Créer le fichier .env
cp .env.example .env

# 4. Initialiser la base de données
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# 5. Lancer l'application
python run.py
```

L'API est maintenant accessible sur `http://localhost:5000` 🎉

## Premier test

### 1. Vérifier que l'API fonctionne
```bash
curl http://localhost:5000/api/health
```

### 2. Créer un utilisateur
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "test_user",
    "email": "test@example.com",
    "password": "password123"
  }'
```

### 3. Se connecter
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "test_user",
    "password": "password123"
  }'
```

**Copiez le token retourné !** Vous en aurez besoin pour les requêtes authentifiées.

### 4. Créer un produit
```bash
curl -X POST http://localhost:5000/api/products \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer VOTRE_TOKEN_ICI" \
  -d '{
    "name": "Mon premier produit",
    "description": "Description du produit",
    "price": 29.99,
    "stock": 100,
    "category": "Test"
  }'
```

### 5. Récupérer tous les produits
```bash
curl http://localhost:5000/api/products
```

## Documentation interactive

Ouvrez votre navigateur sur : `http://localhost:5000/apidocs`

Vous pouvez tester tous les endpoints directement depuis l'interface Swagger !

## Structure de l'API

- `GET /api/health` - Vérifier l'état de l'API
- `POST /api/auth/register` - Créer un compte
- `POST /api/auth/login` - Se connecter
- `GET /api/auth/me` - Infos utilisateur connecté
- `GET /api/products` - Liste des produits (avec pagination/filtres)
- `GET /api/products/<id>` - Détails d'un produit
- `POST /api/products` - Créer un produit (🔒 authentifié)
- `PUT /api/products/<id>` - Modifier un produit (🔒 authentifié)
- `DELETE /api/products/<id>` - Supprimer un produit (🔒 authentifié)

## Exemples avec Python requests

```python
import requests

BASE_URL = "http://localhost:5000/api"

# Inscription
response = requests.post(f"{BASE_URL}/auth/register", json={
    "username": "python_user",
    "email": "python@example.com",
    "password": "secure123"
})
print(response.json())

# Connexion
response = requests.post(f"{BASE_URL}/auth/login", json={
    "username": "python_user",
    "password": "secure123"
})
token = response.json()['access_token']

# Créer un produit
headers = {"Authorization": f"Bearer {token}"}
response = requests.post(f"{BASE_URL}/products",
    headers=headers,
    json={
        "name": "Super produit",
        "price": 49.99,
        "stock": 50
    }
)
print(response.json())
```

## Prochaines étapes

1. Lisez le `README.md` complet pour comprendre l'architecture
2. Explorez le code dans `app/api/` pour voir les routes
3. Regardez `app/models/` pour comprendre les modèles de données
4. Testez avec Postman ou l'interface Swagger
5. Modifiez et expérimentez !

**Bon code ! 🚀**
