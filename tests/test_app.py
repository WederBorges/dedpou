from app import create_app
from config import TestingConfig
import pytest
from requests import status_codes
from tests.conftest import app, client


def test_server(client):
    response = client.get('/')
    assert response.status_code == 200
