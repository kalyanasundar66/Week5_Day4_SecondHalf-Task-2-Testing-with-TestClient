from fastapi import Header, HTTPException

from app.database import Database


# Demo API keys
API_KEYS = {
    "test-api-key-123": "user_1",
    "test-api-key-456": "user_2",
}


def verify_api_key(
    x_api_key: str = Header(default=None),
) -> str:

    if not x_api_key:
        raise HTTPException(
            status_code=401,
            detail="API key missing",
        )

    user_id = API_KEYS.get(x_api_key)

    if not user_id:
        raise HTTPException(
            status_code=403,
            detail="Invalid API key",
        )

    return user_id


# Shared in-memory database
_database = Database()


def get_database() -> Database:
    """Provide the application database."""

    return _database


class LLMService:
    """Simple LLM service."""

    def generate(self, message: str) -> str:
        return f"AI response: {message}"


def get_llm():
    """Provide an LLM service instance."""

    return LLMService()