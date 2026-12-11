from flask import Flask

from config import Config
from music_app.database import init_app, init_db


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    init_app(app)

    from music_app.auth.routes import auth_bp
    from music_app.main.routes import main_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")

    with app.app_context():
        init_db()

    return app


app = create_app()
