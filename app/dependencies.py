from typing import Dict

from fastapi import Header, HTTPException


# Demo API keys.
# In a real application, load these from environment variables
# and use secure password/key hashing.
API_KEYS = {
    "test-api-key-123": "user_1",
    "test-api-key-456": "user_2",
}


def verify_api_key(
    x_api_key: str = Header(default=None),
) -> str:
    """Validate the API key and return the associated user ID."""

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


def get_database() -> Dict:
    """Provide the application database."""

    return {"sessions": {}}


class LLMService:
    """Simple LLM service that can be replaced during testing."""

    def generate(self, message: str) -> str:
        return f"AI response: {message}"


def get_llm():
    """Provide an LLM service instance."""

    return LLMService()