"""
Modèle Product - Représente un produit dans le système
"""
from datetime import datetime
from app import db

class Product(db.Model):
    """
    Modèle produit avec les opérations CRUD complètes

    Attributs:
        id: identifiant unique
        name: nom du produit
        description: description détaillée
        price: prix du produit
        stock: quantité en stock
        category: catégorie du produit
        user_id: ID de l'utilisateur créateur
        created_at: date de création
        updated_at: date de dernière modification
    """
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, index=True)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)
    category = db.Column(db.String(50), index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        """
        Convertit l'objet en dictionnaire pour la sérialisation JSON

        Returns:
            dict: représentation du produit
        """
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'stock': self.stock,
            'category': self.category,
            'user_id': self.user_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

    def __repr__(self):
        return f'<Product {self.name}>'
