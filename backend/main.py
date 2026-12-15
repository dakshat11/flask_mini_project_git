from flask import Flask
from config import Config
from dependencies import db, jwt, init_db
from endpoints import router as bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
jwt.init_app(app)
app.register_blueprint(bp)


# Friendly JSON errors instead of defaults
@jwt.unauthorized_loader
def missing_token(reason):
    return {"error": "Token missing"}, 401

@jwt.expired_token_loader
def expired_token(header, payload):
    return {"error": "Token expired, login again"}, 401

@jwt.invalid_token_loader
def invalid_token(reason):
    return {"error": "Invalid token"}, 401


init_db(app)

if __name__ == "__main__":
    app.run(debug=True)