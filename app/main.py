from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    Request,
)
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from app.dependencies import (
    verify_api_key,
    get_database,
    get_llm,
)


app = FastAPI(
    title="Testing with TestClient",
    description="FastAPI automated testing project",
    version="1.0.0",
)


# Request model
class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=2000,
    )


# Response model
class ChatResponse(BaseModel):
    response: str
    user_id: str


# Custom validation error handler
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
):
    return JSONResponse(
        status_code=422,
        content={
            "detail": "Request validation failed",
            "errors": exc.errors(),
        },
    )
# Custom unhandled exception handler
@app.exception_handler(Exception)
async def unhandled_exception_handler(
    request: Request,
    exc: Exception,
):
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Something went wrong"
        },
    )


# Public health endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy",
    }


# Protected chat endpoint
@app.post("/chat", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    user_id: str = Depends(verify_api_key),
    database=Depends(get_database),
    llm=Depends(get_llm),
):
    result = llm.generate(request.message)

    return ChatResponse(
        response=result,
        user_id=user_id,
    )


# Protected session endpoint
@app.get("/sessions/{session_id}")
def get_session(
    session_id: str,
    user_id: str = Depends(verify_api_key),
    database=Depends(get_database),
):
    session = database.get_session(session_id)

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found",
        )

    return {
        "session_id": session_id,
        "user_id": user_id,
        "data": session,
    }


# Protected endpoint to demonstrate exception handling
@app.get("/test-error")
def test_error(
    user_id: str = Depends(verify_api_key),
):
    raise HTTPException(
        status_code=500,
        detail="Internal server error",
    )