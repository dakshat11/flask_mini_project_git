from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy

# Created empty; connected to the app in main.py
db = SQLAlchemy()
jwt = JWTManager()        # replaces LoginManager

def init_db(app):
    with app.app_context():
        db.create_all()