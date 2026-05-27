from flask import Flask, current_app
from routes.main import main_bp
from routes.auth import auth_bp
from sqlalchemy import create_engine
from database import Base
from models.user import User
from flask_login import LoginManager
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.orm import sessionmaker


def create_app(*, config):

    app = Flask(__name__)

    app.config.from_object(config)

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)

    app.secret_key = 'weder123'
    engine = create_engine(config.SQLALCHEMY_DATABASE_URI)
    session_factory = sessionmaker(engine)
    app.Session = Session

    login_manager = LoginManager()
    login_manager.init_app(app=app)

    @login_manager.user_loader
    def load_user(user_id):
        with Session(current_app.engine) as session:
            return session.get(User, user_id)

    app.engine = engine

    return app
