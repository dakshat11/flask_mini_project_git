from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy

# Created empty; connected to the app in main.py
db = SQLAlchemy()
login_manager = LoginManager()

def init_db(app):
    with app.app_context():
        db.create_all()