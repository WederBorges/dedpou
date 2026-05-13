from app import create_app
from config import TestingConfig
import pytest
from requests import status_codes
from tests.conftest import app, client
from conftest import session
from sqlalchemy.orm import Session
from models.user import User


def test_server(client):
    response = client.get('/')
    assert response.status_code == 200


def test_create_user(session, app):

    user_t = User(
        name='Weder',
        email='weder@gmail.com',
        password='secret_key',
    )

    session.add(user_t)
    session.commit()
    session.refresh(user_t)
