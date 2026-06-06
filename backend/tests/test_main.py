from fastapi.testclient import TestClient
from ..main import app
import pytest

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_analyze_message_validation():
    # Test validation error (missing fields)
    response = client.post("/analyze_message", json={"content": "Hello"})
    assert response.status_code == 422

def test_analyze_call_validation():
    # Test validation error (missing fields)
    response = client.post("/analyze_call", json={"caller_number": "1234567890"})
    assert response.status_code == 422
