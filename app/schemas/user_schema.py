"""
Schémas de validation pour le modèle User
Marshmallow permet de valider les données entrantes et formater les sorties
"""
from marshmallow import Schema, fields, validate, validates, ValidationError

class UserRegistrationSchema(Schema):
    """Schéma pour l'inscription d'un utilisateur"""
    username = fields.Str(
        required=True,
        validate=validate.Length(min=3, max=80),
        error_messages={'required': 'Le nom d\'utilisateur est requis'}
    )
    email = fields.Email(
        required=True,
        error_messages={'required': 'L\'email est requis', 'invalid': 'Email invalide'}
    )
    password = fields.Str(
        required=True,
        validate=validate.Length(min=6),
        load_only=True,  # Ne pas inclure dans les réponses
        error_messages={'required': 'Le mot de passe est requis'}
    )

class UserLoginSchema(Schema):
    """Schéma pour la connexion d'un utilisateur"""
    username = fields.Str(required=True)
    password = fields.Str(required=True, load_only=True)

class UserResponseSchema(Schema):
    """Schéma pour la réponse d'un utilisateur"""
    id = fields.Int(dump_only=True)
    username = fields.Str()
    email = fields.Email()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

class UserUpdateSchema(Schema):
    """Schéma pour la mise à jour d'un utilisateur"""
    username = fields.Str(validate=validate.Length(min=3, max=80))
    email = fields.Email()
