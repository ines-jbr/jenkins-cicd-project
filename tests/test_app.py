import socket

import pytest

from app.app import APP_VERSION, app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_status_code(client):
    response = client.get("/")
    assert response.status_code == 200


def test_home_application_name(client):
    response = client.get("/")
    assert b"DevOps CI/CD Project" in response.data


def test_home_application_version(client):
    response = client.get("/")
    assert APP_VERSION.encode() in response.data


def test_health_status_code(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_health_response_format(client):
    response = client.get("/health")
    assert response.is_json


def test_health_status(client):
    response = client.get("/health")
    data = response.get_json()

    assert data["status"] == "healthy"


def test_health_version(client):
    response = client.get("/health")
    data = response.get_json()

    assert data["version"] == APP_VERSION


def test_health_hostname(client):
    response = client.get("/health")
    data = response.get_json()

    assert data["hostname"] == socket.gethostname()


def test_nonexistent_endpoint(client):
    response = client.get("/nonexistent")
    assert response.status_code == 404
