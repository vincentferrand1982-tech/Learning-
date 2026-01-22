"""
Point d'entrée de l'application Flask
Pour lancer l'application: python run.py
"""
import os
from app import create_app, db

# Créer l'application avec la configuration appropriée
env = os.getenv('FLASK_ENV', 'development')
app = create_app(env)

@app.shell_context_processor
def make_shell_context():
    """
    Rend disponibles automatiquement certains objets dans le shell Flask
    Utilisation: flask shell
    """
    from app.models.user import User
    from app.models.product import Product
    return {'db': db, 'User': User, 'Product': Product}

@app.cli.command()
def init_db():
    """
    Commande personnalisée pour initialiser la base de données
    Utilisation: flask init-db
    """
    db.create_all()
    print('Base de données initialisée!')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
