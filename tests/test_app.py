from app import create_app
from config import TestingConfig
import pytest
from requests import status_codes
from tests.conftest import app, client
from conftest import session, user
from sqlalchemy.orm import Session
from models.user import User
import bcrypt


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


def test_login_user(user, client, session):
    response = client.post(
        'auth/login', data={'email': 'test@example.com', 'password': 'secret'}
    )

    assert response.status_code == 302


def test_not_found_email(user, client, session):
    response = client.post(
        'auth/login',
        data={'email': 'incorrect_email1@example.com', 'password': 'secret'},
    )

    assert response.status_code == 302
    assert response.location == '/auth/login'


def test_incorrect_password(user,client, session):
    response = client.post(
        'auth/login',
        data={'email': 'test@example.com', 'password': 'incorrect_password'},
    )

    assert response.status_code == 302
    assert response.location == '/auth/login'
