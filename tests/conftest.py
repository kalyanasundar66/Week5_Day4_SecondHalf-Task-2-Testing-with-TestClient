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
    # Save existing dependency overrides
    previous_overrides = app.dependency_overrides.copy()

    mock_database = MockDatabase()
    mock_llm = MockLLM()

    def override_database():
        return mock_database

    def override_llm():
        return mock_llm

    app.dependency_overrides[get_database] = override_database
    app.dependency_overrides[get_llm] = override_llm

    try:
        with TestClient(
            app,
            headers={"x-api-key": "test-api-key-123"},
        ) as test_client:
            yield test_client

    finally:
        # Restore original dependency overrides
        app.dependency_overrides.clear()
        app.dependency_overrides.update(previous_overrides)
