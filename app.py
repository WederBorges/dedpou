from flask import Flask
from routes.main import main_bp
from sqlalchemy import create_engine
from database import Base
from models.user import User


def create_app(*, config):

    app = Flask(__name__)

    app.config.from_object(config)

    app.register_blueprint(main_bp)

    engine = create_engine(config.SQLALCHEMY_DATABASE_URI)


    return app
