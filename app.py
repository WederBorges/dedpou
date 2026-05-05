from flask import Flask
from routes.main import main_bp


def create_app(*, config):
    app = Flask(__name__)
    app.config.from_object(config)
    app.register_blueprint(main_bp)
    return app
