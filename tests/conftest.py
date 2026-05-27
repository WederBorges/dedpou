import pytest
from app import create_app
from config import TestingConfig
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from database import Base
from models.user import User
import bcrypt
from flask import current_app


@pytest.fixture
def app():
    app = create_app(config=TestingConfig)
    yield app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture()
def runner(app):
    return app.test_cli_runner()


@pytest.fixture()
def session(app):
    Base.metadata.create_all(app.engine)
    with Session(app.engine) as session:
        yield session


@pytest.fixture()
def user(session, app):
    password_hashed = bcrypt.hashpw('secret'.encode('utf-8'), bcrypt.gensalt()).decode(
        'utf-8'
    )
    user = User(name='test', email='test@example.com', password=password_hashed)

    session.add(user)
    session.commit()
    session.refresh(user)
    return user
