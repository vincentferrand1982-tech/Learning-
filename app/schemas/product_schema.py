"""
Schémas de validation pour le modèle Product
"""
from marshmallow import Schema, fields, validate

class ProductCreateSchema(Schema):
    """Schéma pour la création d'un produit"""
    name = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=100),
        error_messages={'required': 'Le nom du produit est requis'}
    )
    description = fields.Str()
    price = fields.Float(
        required=True,
        validate=validate.Range(min=0),
        error_messages={'required': 'Le prix est requis'}
    )
    stock = fields.Int(
        validate=validate.Range(min=0),
        missing=0  # Valeur par défaut
    )
    category = fields.Str(validate=validate.Length(max=50))

class ProductUpdateSchema(Schema):
    """Schéma pour la mise à jour d'un produit"""
    name = fields.Str(validate=validate.Length(min=1, max=100))
    description = fields.Str()
    price = fields.Float(validate=validate.Range(min=0))
    stock = fields.Int(validate=validate.Range(min=0))
    category = fields.Str(validate=validate.Length(max=50))

class ProductResponseSchema(Schema):
    """Schéma pour la réponse d'un produit"""
    id = fields.Int(dump_only=True)
    name = fields.Str()
    description = fields.Str()
    price = fields.Float()
    stock = fields.Int()
    category = fields.Str()
    user_id = fields.Int()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
