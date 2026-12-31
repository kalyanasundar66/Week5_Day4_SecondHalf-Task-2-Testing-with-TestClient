# FastAPI Testing with TestClient

[![FastAPI Tests](https://github.com/kalyanasundar66/Week5_Day4_SecondHalf-Task-2-Testing-with-TestClient/actions/workflows/tests.yml/badge.svg)](https://github.com/kalyanasundar66/Week5_Day4_SecondHalf-Task-2-Testing-with-TestClient/actions/workflows/tests.yml)

## Project Overview

This project demonstrates automated API testing using **FastAPI TestClient, Pytest, Mocking, Dependency Overrides and Code Coverage**.

The objective is to test FastAPI endpoints without requiring an actual external LLM service or production database.

The project includes reusable pytest fixtures, mocked dependencies, API validation, authentication testing, error handling and automated GitHub Actions execution.

## Project Objectives

- Write at least 8 automated pytest tests using FastAPI TestClient.
- Test health, authentication, validation and chat endpoints.
- Mock LLM responses during testing.
- Replace LLM and database dependencies using `app.dependency_overrides`.
- Create reusable fixtures in `conftest.py`.
- Achieve minimum 80% code coverage.
- Automate testing using GitHub Actions.
- Commit tests on a dedicated feature branch.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Programming language |
| FastAPI | API development |
| Pytest | Automated testing |
| TestClient | HTTP endpoint testing |
| HTTPX / HTTPX2 | HTTP client dependencies |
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

Endpoint:

```http
GET /health
```

Returns the application health status.

Expected response:

```json
{
  "status": "healthy"
}
```

### 2. API Authentication

The application includes an API-key authentication dependency.

Header:

```http
x-api-key: your-api-key
```

Authentication scenarios:

| Scenario | HTTP Status |
|---|---:|
| Missing API key | 401 |
| Invalid API key | 403 |
| Valid authentication | 200 |

The current implementation uses demonstration API keys. Production authentication should use secure key storage and database-backed verification.

### 3. Chat Endpoint

Endpoint:

```http
POST /chat
```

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

Endpoint:

```http
GET /sessions/{session_id}
```

Tests cover successful session retrieval and missing sessions.

Expected missing-session response:

```json
{
  "detail": "Session not found"
}
```

### 5. Custom Validation and Error Handling

The application validates chat messages using Pydantic.

- Empty messages return HTTP 422.
- Custom validation responses include error details.
- HTTP exceptions return appropriate status codes and messages.

## Testing Implementation

The project contains 12 automated tests.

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

The tests use the real API-key verification dependency rather than overriding authentication. This ensures that missing, invalid and valid API-key scenarios are genuinely tested.

The dependency overrides are cleared after the client fixture finishes.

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

**Latest verified local execution:**

| Metric | Result |
|---|---:|
| Total tests | 12 |
| Passed | 12 |
| Failed | 0 |
| Total statements | 54 |
| Missed statements | 3 |
| Code coverage | **94.44%** |
| Required coverage | 80% |

### Module-wise Coverage

| Module | Coverage |
|---|---:|
| app/__init__.py | 100% |
| app/database.py | 100% |
| app/dependencies.py | 83% |
| app/main.py | 100% |
| **Total** | **94.44%** |

The project exceeds the required 80% code coverage.

## GitHub Actions – Continuous Integration

GitHub Actions automatically executes the test suite when changes are pushed to the configured branches or when a pull request targets `main`.

Workflow file:

```text
.github/workflows/tests.yml
```

Workflow steps:

1. Checkout repository.
2. Set up Python 3.14.
3. Install dependencies.
4. Run pytest with coverage.
5. Enforce the minimum 80% coverage requirement.

A successful workflow indicates that the automated test job completed successfully.

### GitHub Actions Status

[View GitHub Actions](https://github.com/kalyanasundar66/Week5_Day4_SecondHalf-Task-2-Testing-with-TestClient/actions)

## Git Branch and Version Control

Feature branch:

```text
feature/testing-with-testclient
```

Initial commit:

```text
Add FastAPI TestClient tests and 92 percent coverage
```

Documentation and CI commit:

```text
Add project documentation and GitHub Actions workflow
```

Latest dependency and test correction commit:

```text
eda40f2
Fix database dependency and resolve TestClient warning
```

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
- Exception handling
- Code coverage analysis
- Git feature branches
- GitHub Actions CI

## Key Learnings

This project demonstrates how to test FastAPI applications independently of external services.

Using TestClient and dependency overrides makes it possible to validate API behavior, mock external dependencies and measure code coverage.

Automated GitHub Actions testing provides continuous verification whenever code changes are pushed.

## Future Improvements

- Integrate a persistent SQL database.
- Add more comprehensive authentication tests.
- Add tests for LLM failures and database exceptions.
- Add integration tests for real database dependencies.
- Improve dependency compatibility and version pinning.
- Add test coverage for all dependency branches.

## Author

**Kalyana Sundar**

GitHub: [@kalyanasundar66](https://github.com/kalyanasundar66)

Project Repository:

[Week5 Day4 SecondHalf – Task 2: Testing with TestClient](https://github.com/kalyanasundar66/Week5_Day4_SecondHalf-Task-2-Testing-with-TestClient)

---

**Project Result: 12 Tests Passed | 94.44% Code Coverage | GitHub Actions Successful**
