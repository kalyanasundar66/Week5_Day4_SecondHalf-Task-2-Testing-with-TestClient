# FastAPI Testing with TestClient

[![FastAPI Tests](https://github.com/kalyanasundar66/Week5_Day4_SecondHalf-Task-2-Testing-with-TestClient/actions/workflows/tests.yml/badge.svg)](https://github.com/kalyanasundar66/Week5_Day4_SecondHalf-Task-2-Testing-with-TestClient/actions/workflows/tests.yml)

## Project Overview

This project demonstrates automated API testing using **FastAPI TestClient, Pytest, Mocking, Dependency Overrides and Code Coverage**.

The objective is to test FastAPI endpoints without requiring an external LLM service or production database.

The project includes reusable pytest fixtures, mocked dependencies, API validation, authentication testing, exception handling and automated GitHub Actions execution.

## Project Objectives

- Write automated pytest tests using FastAPI TestClient.
- Test health, authentication, validation and chat endpoints.
- Mock LLM responses during testing.
- Replace LLM and database dependencies using `app.dependency_overrides`.
- Create reusable fixtures in `conftest.py`.
- Test custom validation and unhandled exception handlers.
- Achieve minimum 80% code coverage.
- Automate testing using GitHub Actions.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Programming language |
| FastAPI | API development |
| Pytest | Automated testing |
| TestClient | HTTP endpoint testing |
| HTTPX | HTTP client dependency for TestClient |
| Pytest-cov | Code coverage measurement |
| Pydantic | Request validation |
| Git | Version control |
| GitHub | Repository hosting |
| GitHub Actions | Continuous integration |

## Project Structure

```text
Testing with TestClient/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── dependencies.py
│   └── database.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_api.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## Application Features

### 1. Health Endpoint

**Endpoint:** `GET /health`

This is a public endpoint and does not require API-key authentication.

Expected response:

```json
{
  "status": "healthy"
}
```

### 2. API Authentication

The application uses an API-key authentication dependency.

**Header:**

```http
x-api-key: your-api-key
```

Authentication scenarios:

| Scenario | HTTP Status |
|---|---:|
| Missing API key | 401 |
| Invalid API key | 403 |
| Valid API key | 200 |

The current implementation uses demonstration API keys. Production authentication should use secure API-key storage and database-backed verification.

### 3. Chat Endpoint

**Endpoint:** `POST /chat`

Example request:

```json
{
  "message": "Hello AI"
}
```

Example mocked response:

```json
{
  "response": "Mocked response: Hello AI",
  "user_id": "user_1"
}
```

The LLM dependency is replaced with a mock implementation during testing, avoiding external API calls.

### 4. Session Endpoint

**Endpoint:** `GET /sessions/{session_id}`

Tests cover successful session retrieval and missing sessions.

Example missing-session response:

```json
{
  "detail": "Session not found"
}
```

### 5. Custom Validation and Exception Handling

The application implements custom exception handlers.

**Request validation handler:**

- Empty chat messages return HTTP 422.
- Validation responses include a custom detail message and validation errors.

Example:

```json
{
  "detail": "Request validation failed",
  "errors": []
}
```

**Unhandled exception handler:**

Unexpected application exceptions return HTTP 500 with a controlled response.

```json
{
  "detail": "Something went wrong"
}
```

The application also demonstrates HTTP exception handling through `/test-error`.

## Testing Implementation

The project contains **16 automated pytest tests**.

| No. | Test Case | Expected Result |
|---:|---|---|
| 1 | Health endpoint | 200 |
| 2 | Missing API key | 401 |
| 3 | Invalid API key | 403 |
| 4 | Valid authentication | 200 |
| 5 | Empty chat message | 422 |
| 6 | Chat success with mocked LLM | 200 |
| 7 | Session not found | 404 |
| 8 | HTTP error handler | 500 |
| 9 | Existing session | 200 |
| 10 | Unknown route | 404 |
| 11 | Database session creation | Passed |
| 12 | Database session retrieval | Passed |
| 13 | Shared database dependency | Passed |
| 14 | LLM service generation | Passed |
| 15 | LLM dependency provider | Passed |
| 16 | Custom unhandled exception handler | 500 |

### Custom Exception Handler Test

The test uses a `BrokenLLM` mock that deliberately raises a `RuntimeError`.

```python
class BrokenLLM:
    def generate(self, message: str):
        raise RuntimeError("LLM service failed")
```

The test overrides the LLM dependency and uses:

```python
TestClient(app, raise_server_exceptions=False)
```

This allows the test to verify the custom HTTP 500 response instead of re-raising the underlying server exception.

Expected result:

```json
{
  "detail": "Something went wrong"
}
```

## Pytest Fixtures and Mocking

Reusable fixtures are implemented in:

```text
tests/conftest.py
```

The project provides:

- `client` – reusable FastAPI TestClient.
- `MockLLM` – mocked LLM implementation.
- `MockDatabase` – mocked database implementation.

### Dependency Overrides

FastAPI dependency overrides replace the actual LLM and database dependencies during testing.

```python
app.dependency_overrides[get_database] = override_database

app.dependency_overrides[get_llm] = override_llm
```

The tests use the real API-key verification dependency rather than overriding authentication. This ensures missing, invalid and valid API-key scenarios are tested.

The reusable client fixture restores the previous dependency override state after the fixture finishes.

This approach makes tests independent of external LLM services and production database infrastructure.

## Installation and Setup

### 1. Clone the repository

```powershell
git clone https://github.com/kalyanasundar66/Week5_Day4_SecondHalf-Task-2-Testing-with-TestClient.git
```

### 2. Navigate to the project

```powershell
cd Week5_Day4_SecondHalf-Task-2-Testing-with-TestClient
```

### 3. Create virtual environment

```powershell
python -m venv .venv
```

### 4. Activate virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running Tests

### Run all tests

```powershell
python -m pytest -v
```

### Run tests with coverage

```powershell
python -m pytest --cov=app --cov-report=term-missing
```

### Generate HTML coverage report

```powershell
python -m pytest --cov=app --cov-report=html
```

Open the report:

```powershell
Start-Process htmlcov\index.html
```

### Enforce minimum 80% coverage

```powershell
python -m pytest --cov=app --cov-report=term-missing --cov-fail-under=80
```

## Test Results

**Latest verified local execution — Python 3.14.10**

| Metric | Result |
|---|---:|
| Total tests | 16 |
| Passed | 16 |
| Failed | 0 |
| Total statements | 57 |
| Missed statements | 0 |
| Code coverage | **100%** |
| Required coverage | 80% |

### Module-wise Coverage

| Module | Statements | Missed | Coverage |
|---|---:|---:|---:|
| app/__init__.py | 0 | 0 | 100% |
| app/database.py | 8 | 0 | 100% |
| app/dependencies.py | 18 | 0 | 100% |
| app/main.py | 31 | 0 | 100% |
| **Total** | **57** | **0** | **100%** |

All measured application statements were executed by the test suite.

## GitHub Actions – Continuous Integration

GitHub Actions automatically executes the test suite when changes are pushed to the configured branches or when a pull request targets `main`.

**Workflow file:**

```text
.github/workflows/tests.yml
```

Workflow steps:

1. Checkout repository.
2. Set up Python 3.14.
3. Install dependencies.
4. Run pytest with coverage.
5. Enforce the minimum 80% coverage requirement.

Coverage command:

```bash
python -m pytest --cov=app --cov-report=term-missing --cov-fail-under=80
```

A successful workflow indicates that the automated test job completed successfully.

[View GitHub Actions](https://github.com/kalyanasundar66/Week5_Day4_SecondHalf-Task-2-Testing-with-TestClient/actions)

## Git Branch and Version Control

**Feature branch:**

```text
feature/testing-with-testclient
```

The project uses a dedicated feature branch for development and automated testing.

## Concepts Learned

- FastAPI TestClient
- Pytest test functions
- Reusable pytest fixtures
- Mocking external services
- Dependency injection
- Dependency overrides
- API authentication testing
- HTTP status code validation
- Pydantic request validation
- Custom exception handling
- Testing unexpected application errors
- Code coverage analysis
- Git feature branches
- GitHub Actions CI

## Key Learnings

This project demonstrates how to test FastAPI applications independently of external services.

Using TestClient and dependency overrides makes it possible to validate API behavior, mock external dependencies and measure code coverage.

Testing both HTTP exceptions and unexpected application exceptions provides better coverage of API error-handling behavior.

Automated GitHub Actions testing provides continuous verification whenever code changes are pushed.

## Future Improvements

- Integrate a persistent SQL database.
- Add integration tests for real database dependencies.
- Improve dependency compatibility and version pinning.
- Add more authentication and boundary-value tests.
- Expand testing for database failure scenarios.

## Author

**Kalyana Sundar**

GitHub: [@kalyanasundar66](https://github.com/kalyanasundar66)

**Project Repository:**

[Week5 Day4 SecondHalf – Task 2: Testing with TestClient](https://github.com/kalyanasundar66/Week5_Day4_SecondHalf-Task-2-Testing-with-TestClient)

---

**Project Result: 16 Tests Passed | 100% Code Coverage | Custom Exception Handling Tested | GitHub Actions Workflow Included**
