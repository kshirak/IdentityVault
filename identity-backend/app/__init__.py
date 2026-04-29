from flask import Flask
from flask_cors import CORS
from config import Config
from app.extensions import db   # Not from app

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app)
    db.init_app(app)

    from app.routes.kyc import kyc_bp
    from app.routes.wallet import wallet_bp   # MOVE inside function

    app.register_blueprint(kyc_bp)
    app.register_blueprint(wallet_bp)

    return app