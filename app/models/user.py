"""
Modèle User - Représente un utilisateur de l'API
"""
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from app import db

class User(db.Model):
    """
    Modèle utilisateur avec gestion de l'authentification

    Attributs:
        id: identifiant unique
        username: nom d'utilisateur (unique)
        email: adresse email (unique)
        password_hash: mot de passe hashé
        created_at: date de création
        updated_at: date de dernière modification
    """
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relation avec les produits (un utilisateur peut créer plusieurs produits)
    products = db.relationship('Product', backref='creator', lazy='dynamic', cascade='all, delete-orphan')

    def set_password(self, password):
        """Hash le mot de passe avant de le stocker"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Vérifie si le mot de passe correspond au hash"""
        return check_password_hash(self.password_hash, password)

    def to_dict(self, include_email=False):
        """
        Convertit l'objet en dictionnaire

        Args:
            include_email: inclure l'email dans la réponse (False par défaut pour la sécurité)

        Returns:
            dict: représentation de l'utilisateur
        """
        data = {
            'id': self.id,
            'username': self.username,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
        if include_email:
            data['email'] = self.email
        return data

    def __repr__(self):
        return f'<User {self.username}>'
