import pytest
from app import create_app
from config import TestingConfig
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from database import Base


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
def session():
    engine = create_engine(TestingConfig.SQLALCHEMY_DATABASE_URI)
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
