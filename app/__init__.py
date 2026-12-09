from flask import Flask
from config import DevelopmentConfig
from app.extensions import db, login_manager, csrf, sess, limiter


def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)

    if not app.config.get("SECRET_KEY"):
        raise RuntimeError("SECRET_KEY is missing: set it in your .env file.")
    # Collega le estensioni all'app (pattern init_app)
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    # sess.init_app(app)
    limiter.init_app(app)

    # Registra i Blueprint

    return app