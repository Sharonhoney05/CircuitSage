import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app, get_db
from app.database import Base
from app.models import User


# Create an isolated in-memory test database
TEST_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


@pytest.fixture
def db_session():
    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    yield db

    db.close()
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.pop(get_db, None)


# ---------- Registration Tests ----------

def test_user_registration(client, db_session):
    response = client.post(
        "/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "TestPassword@123"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Registration successful!"

    user = db_session.query(User).filter(
        User.username == "testuser"
    ).first()

    assert user is not None
    assert user.hashed_password != "TestPassword@123"


def test_duplicate_username_registration(client):
    user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "TestPassword@123"
    }

    first_response = client.post("/register", json=user_data)
    second_response = client.post(
        "/register",
        json={
            "username": "testuser",
            "email": "another@example.com",
            "password": "AnotherPassword@123"
        }
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 409


def test_duplicate_email_registration(client):
    client.post(
        "/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "TestPassword@123"
        }
    )

    response = client.post(
        "/register",
        json={
            "username": "anotheruser",
            "email": "test@example.com",
            "password": "AnotherPassword@123"
        }
    )

    assert response.status_code == 409


# ---------- Login Tests ----------

def test_user_login(client):
    client.post(
        "/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "TestPassword@123"
        }
    )

    response = client.post(
        "/login",
        json={
            "username_or_email": "testuser",
            "password": "TestPassword@123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_with_incorrect_password(client):
    client.post(
        "/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "TestPassword@123"
        }
    )

    response = client.post(
        "/login",
        json={
            "username_or_email": "testuser",
            "password": "WrongPassword@123"
        }
    )

    assert response.status_code == 401


# ---------- JWT Authentication Tests ----------

def test_missing_token_rejected(client):
    response = client.get("/questions")

    assert response.status_code == 401


def test_invalid_token_rejected(client):
    response = client.get(
        "/questions",
        headers={
            "Authorization": "Bearer invalid-token"
        }
    )

    assert response.status_code == 401


# ---------- User Data Isolation Tests ----------

def register_and_login(client, username, email):
    password = "TestPassword@123"

    register_response = client.post(
        "/register",
        json={
            "username": username,
            "email": email,
            "password": password
        }
    )

    assert register_response.status_code == 200

    login_response = client.post(
        "/login",
        json={
            "username_or_email": username,
            "password": password
        }
    )

    assert login_response.status_code == 200

    return login_response.json()["access_token"]


def test_users_cannot_view_each_others_questions(client):
    token_a = register_and_login(
        client, "user_a", "usera@example.com"
    )

    token_b = register_and_login(
        client, "user_b", "userb@example.com"
    )

    question_response = client.post(
        "/ask",
        json={"question": "Why is my LED not glowing?"},
        headers={"Authorization": f"Bearer {token_a}"}
    )

    assert question_response.status_code == 200

    response = client.get(
        "/questions",
        headers={"Authorization": f"Bearer {token_b}"}
    )

    assert response.status_code == 200
    assert response.json() == []


def test_users_cannot_update_each_others_questions(client):
    token_a = register_and_login(
        client, "user_a", "usera@example.com"
    )

    token_b = register_and_login(
        client, "user_b", "userb@example.com"
    )

    question_response = client.post(
        "/ask",
        json={"question": "Why is my LED not glowing?"},
        headers={"Authorization": f"Bearer {token_a}"}
    )

    question_id = question_response.json()["id"]

    response = client.put(
        f"/questions/{question_id}",
        json={"question": "Updated by another user"},
        headers={"Authorization": f"Bearer {token_b}"}
    )

    assert response.status_code == 404

def test_users_cannot_delete_each_others_questions(client):
    token_a = register_and_login(
        client, "user_a", "usera@example.com"
    )

    token_b = register_and_login(
        client, "user_b", "userb@example.com"
    )

    question_response = client.post(
        "/ask",
        json={"question": "Why is my LED not glowing?"},
        headers={"Authorization": f"Bearer {token_a}"}
    )

    question_id = question_response.json()["id"]

    response = client.delete(
        f"/questions/{question_id}",
        headers={"Authorization": f"Bearer {token_b}"}
    )

    assert response.status_code == 404
