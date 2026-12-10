from flask import Flask

from config import DevelopmentConfig
from app.extensions import db, login_manager, csrf, limiter

from app.seed_db import seed_roles


def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)

    if not app.config.get("SECRET_KEY"):
        raise RuntimeError("SECRET_KEY is missing: set it in your .env file.")
    
    # Collega le estensioni all'app (pattern init_app)
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    limiter.init_app(app)

    with app.app_context(): # with Connection
        db.create_all() # Crea tutto quello che non esiste
        seed_roles()

    # Registra i Blueprint
    from app.blueprints.admin import bp as admin_bp
    from app.blueprints.auth import bp as auth_bp
    from app.blueprints.main import bp as main_bp

    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(main_bp)

    return app