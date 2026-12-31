# Testing with TestClient

## Overview

FastAPI automated API testing using pytest and TestClient.

## Technologies

- Python 3.14
- FastAPI
- Pytest
- HTTPX
- Pytest-cov
- GitHub Actions

## Features

- Health endpoint testing
- Authentication testing
- Request validation
- Mocked LLM responses
- Database dependency overrides
- Error handler testing
- Session testing
- Automated code coverage
- GitHub Actions CI

## Project Structure

```text
app/
    __init__.py
    main.py
    dependencies.py
    database.py

tests/
    __init__.py
    conftest.py
    test_api.py

.github/
    workflows/
        tests.yml