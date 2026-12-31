from fastapi.testclient import TestClient

from app.database import Database
from app.main import app

from app.dependencies import (
    get_database,
    get_llm,
    LLMService,
)

def test_health_endpoint(client):
    """Test 1: Health endpoint."""

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }


def test_authentication_missing_key():
    """Test 2: Missing API key returns 401."""

    app.dependency_overrides.clear()

    with TestClient(app) as test_client:
        response = test_client.get("/sessions/session-123")

    assert response.status_code == 401
    assert response.json()["detail"] == "API key missing"


def test_authentication_invalid_key():
    """Test 3: Invalid API key returns 403."""

    app.dependency_overrides.clear()

    with TestClient(app) as test_client:
        response = test_client.get(
            "/sessions/session-123",
            headers={"x-api-key": "wrong-key"},
        )

    assert response.status_code == 403
    assert response.json()["detail"] == "Invalid API key"


def test_authentication_valid_key(client):
    """Test 4: Valid API key is verified."""

    response = client.get(
        "/sessions/session-123"
    )

    assert response.status_code == 200
    assert response.json()["user_id"] == "user_1"


def test_chat_validation(client):
    """Test 5: Empty message returns 422."""

    response = client.post(
        "/chat",
        json={"message": ""},
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Request validation failed"


def test_chat_success_with_mocked_llm(client):
    """Test 6: Chat endpoint returns mocked LLM response."""

    response = client.post(
        "/chat",
        json={"message": "Hello AI"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["response"] == "Mocked response: Hello AI"
    assert data["user_id"] == "user_1"


def test_session_not_found(client):
    """Test 7: Missing session returns 404."""

    response = client.get(
        "/sessions/unknown-session"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Session not found"


def test_error_handler(client):
    """Test 8: HTTP error handler returns expected response."""

    response = client.get("/test-error")

    assert response.status_code == 500
    assert response.json()["detail"] == "Internal server error"


def test_session_success(client):
    """Test 9: Existing session returns session data."""

    response = client.get(
        "/sessions/session-123"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["session_id"] == "session-123"
    assert data["data"]["message"] == "Hello"


def test_unknown_route(client):
    """Test 10: Unknown route returns 404."""

    response = client.get("/unknown-route")

    assert response.status_code == 404


def test_database_create_session():
    """Test 11: Create a database session."""

    database = Database()

    result = database.create_session(
        "session-456",
        {"message": "Hello"}
    )

    assert result == {"message": "Hello"}
    assert "session-456" in database.sessions


def test_database_get_session():
    """Test 12: Retrieve a database session."""

    database = Database()

    database.create_session(
        "session-789",
        {"message": "Testing"}
    )

    result = database.get_session("session-789")

    assert result == {"message": "Testing"}

    missing = database.get_session("unknown")

    assert missing is None


def test_get_database_returns_shared_instance():
    """Test 13: Database dependency returns a shared instance."""

    database = get_database()

    assert isinstance(database, Database)
    assert database is get_database()


def test_llm_service_generate():
    """Test 14: LLM service generates a response."""

    llm = LLMService()

    result = llm.generate("Hello AI")

    assert result == "AI response: Hello AI"


def test_get_llm_returns_llm_service():
    """Test 15: LLM dependency returns an LLMService instance."""

    llm = get_llm()

    assert isinstance(llm, LLMService)


def test_unhandled_exception_handler(client):
    class BrokenLLM:
        def generate(self, message: str):
            raise RuntimeError("LLM service failed")

    app.dependency_overrides[get_llm] = lambda: BrokenLLM()

    with TestClient(app, raise_server_exceptions=False) as safe_client:
        response = safe_client.post(
            "/chat",
            json={"message": "Hello"},
            headers={"x-api-key": "test-api-key-123"},
        )

    assert response.status_code == 500
    assert response.json() == {
        "detail": "Something went wrong"
    }