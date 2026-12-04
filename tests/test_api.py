
from fastapi.testclient import TestClient

from app.main import app, get_db

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to CircuitSage!"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "Healthy"


def test_ask_question_validation():
    response = client.post(
        "/ask",
        json={"question": "Hi"}
    )

    assert response.status_code == 422


def test_troubleshoot_validation():
    response = client.post(
        "/troubleshoot",
        json={"problem": "Hi"}
    )

    assert response.status_code == 422


def test_troubleshoot_unknown_problem():
    response = client.post(
        "/troubleshoot",
        json={"problem": "Unknown electronic issue"}
    )

    assert response.status_code == 404
