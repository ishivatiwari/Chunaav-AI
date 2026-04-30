import pytest
import os
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture(autouse=True)
def mock_env(monkeypatch):
    monkeypatch.setenv("GOOGLE_API_KEY", "mock_key")
    monkeypatch.setenv("ENVIRONMENT", "test")
