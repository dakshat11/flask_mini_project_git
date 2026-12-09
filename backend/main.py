import json
from flask import Flask
from config import Config
from dependencies import db, login_manager, init_db
from models import User, Student
from endpoints import router

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
login_manager.init_app(app)

app.register_blueprint(router)


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

@login_manager.unauthorized_handler
def unauthorized():
    return {"error": "Login required"}, 401



init_db(app)

if __name__ == "__main__":
    app.run(debug=True)