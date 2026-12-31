import pytest
from fastapi.testclient import TestClient
from app.main import app

from app.dependencies import (
    get_database,
    get_llm,
)

# Mock database
class MockDatabase:

    def __init__(self):
        self.sessions = {
            "session-123": {
                "message": "Hello",
                "response": "Hi there!",
            }
        }

    def get_session(self, session_id):
        return self.sessions.get(session_id)


# Mock LLM
class MockLLM:

    def generate(self, message: str):
        return f"Mocked response: {message}"


@pytest.fixture
def client():

    mock_database = MockDatabase()
    mock_llm = MockLLM()

    def override_database():
        return mock_database

    def override_llm():
        return mock_llm

    app.dependency_overrides[get_database] = override_database
    app.dependency_overrides[get_llm] = override_llm

    with TestClient(
        app,
        headers={"x-api-key": "test-api-key-123"},
    ) as test_client:

        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def authenticated_client(client):
    return client


@pytest.fixture
def valid_headers():
    return {
        "x-api-key": "test-api-key-123"
    }