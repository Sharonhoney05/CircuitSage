from fastapi.testclient import TestClient
from sqlalchemy.exc import SQLAlchemyError

from app.main import app, get_db, get_current_user
from types import SimpleNamespace


# Simulate a database session that fails during commit
class FailingDatabaseSession:

    def __init__(self):
        self.rollback_called = False

    def add(self, question):
        pass

    def commit(self):
        raise SQLAlchemyError("Simulated database failure")

    def rollback(self):
        self.rollback_called = True


def test_ask_returns_500_and_rolls_back_on_database_error():

    db = FailingDatabaseSession()

    def override_get_db():
        yield db

    test_user = SimpleNamespace(
        id=1,
        username="testuser",
        email="test@example.com"
    )

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_user] = lambda: test_user

    try:
        client = TestClient(app)

        response = client.post(
            "/ask",
            json={"question": "Why is my LED flickering?"}
        )

    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 500
    assert response.json()["detail"] == (
        "Unable to save your question. Please try again."
    )
    assert db.rollback_called is True


def test_update_returns_500_and_rolls_back_on_database_error():

    class FakeQuestion:
        id = 1
        question = "Old question"

    fake_question = FakeQuestion()

    class FakeQuery:
        def filter(self, *conditions):
            return self

        def first(self):
            return fake_question

    class UpdateFailingDatabaseSession(FailingDatabaseSession):
        def query(self, model):
            return FakeQuery()

    db = UpdateFailingDatabaseSession()

    def override_get_db():
        yield db

    test_user = SimpleNamespace(
        id=1,
        username="testuser",
        email="test@example.com"
    )

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_user] = lambda: test_user

    try:
        client = TestClient(app)

        response = client.put(
            "/questions/1",
            json={"question": "Why is my circuit overheating?"}
        )

    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 500
    assert response.json()["detail"] == (
        "Unable to update the question. Please try again."
    )
    assert db.rollback_called is True


def test_delete_returns_500_and_rolls_back_on_database_error():

    class FakeQuestion:
        id = 1
        question = "Test question"

    fake_question = FakeQuestion()

    class FakeQuery:
        def filter(self, *conditions):
            return self

        def first(self):
            return fake_question

    class DeleteFailingDatabaseSession(FailingDatabaseSession):

        def query(self, model):
            return FakeQuery()

        def delete(self, question):
            pass

    db = DeleteFailingDatabaseSession()

    def override_get_db():
        yield db

    test_user = SimpleNamespace(
        id=1,
        username="testuser",
        email="test@example.com"
    )

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_user] = lambda: test_user

    try:
        client = TestClient(app)

        response = client.delete("/questions/1")

    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 500
    assert response.json()["detail"] == (
        "Unable to delete the question. Please try again."
    )
    assert db.rollback_called is True
