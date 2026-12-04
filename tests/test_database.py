
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from app.main import app, get_db
from app.database import Base


# Create an isolated in-memory SQLite database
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


# Create fresh database tables for every test
@pytest.fixture
def db_session():
    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=test_engine)


# Override the application's database dependency
@pytest.fixture
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


# Test question creation
def test_create_question(client):

    response = client.post(
        "/ask",
        json={"question": "What is a resistor?"}
    )

    assert response.status_code == 200
    assert response.json()["received_question"] == "What is a resistor?"


# Test retrieving questions
def test_get_questions(client):

    client.post(
        "/ask",
        json={"question": "What is a capacitor?"}
    )

    response = client.get("/questions")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["question"] == "What is a capacitor?"


# Test updating a question
def test_update_question(client):

    create_response = client.post(
        "/ask",
        json={"question": "What is a diode?"}
    )

    question_id = create_response.json()["id"]

    response = client.put(
        f"/questions/{question_id}",
        json={"question": "What is an LED?"}
    )

    assert response.status_code == 200
    assert response.json()["updated_question"] == "What is an LED?"


# Test deleting a question
def test_delete_question(client):

    create_response = client.post(
        "/ask",
        json={"question": "What is a transistor?"}
    )

    question_id = create_response.json()["id"]

    response = client.delete(f"/questions/{question_id}")

    assert response.status_code == 200
    assert response.json()["deleted_id"] == question_id

    questions_response = client.get("/questions")

    assert questions_response.json() == []


# Test updating a nonexistent question
def test_update_missing_question(client):

    response = client.put(
        "/questions/999",
        json={"question": "What is a circuit?"}
    )

    assert response.status_code == 404


# Test deleting a nonexistent question
def test_delete_missing_question(client):

    response = client.delete("/questions/999")

    assert response.status_code == 404

# Test searching questions by keyword
def test_search_questions(client):

    client.post(
        "/ask",
        json={"question": "What is a resistor?"}
    )

    client.post(
        "/ask",
        json={"question": "What is a capacitor?"}
    )

    response = client.get("/questions?search=resistor")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert "resistor" in response.json()[0]["question"].lower()


# Test limiting the number of questions
def test_limit_questions(client):

    for i in range(5):
        client.post(
            "/ask",
            json={"question": f"What is component number {i}?"}
        )

    response = client.get("/questions?limit=2")

    assert response.status_code == 200
    assert len(response.json()) == 2


# Test pagination using skip
def test_skip_questions(client):

    for i in range(5):
        client.post(
            "/ask",
            json={"question": f"What is component number {i}?"}
        )

    response = client.get("/questions?limit=2&skip=2")

    assert response.status_code == 200
    assert len(response.json()) == 2


# Test invalid pagination parameters
def test_invalid_limit(client):

    response = client.get("/questions?limit=0")

    assert response.status_code == 422
# Test rejecting whitespace-only search
def test_search_whitespace_only(client):

    response = client.get("/questions?search=%20%20%20")

    assert response.status_code == 422
    assert response.json()["detail"] == "Search keyword cannot be empty"