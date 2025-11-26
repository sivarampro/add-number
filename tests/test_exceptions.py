import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_invalid_number_format():
    """Test that non-numeric strings return a 400 Bad Request."""
    response = client.post("/add", json={"numbers": [1, "invalid_number"]})
    assert response.status_code == 400
    assert "Invalid number format" in response.json()["detail"]

def test_missing_field():
    """Test that missing required fields return a 422 Validation Error."""
    response = client.post("/add", json={})
    assert response.status_code == 422

def test_min_items_validation():
    """Test that providing fewer than 2 numbers returns a 422 Validation Error."""
    response = client.post("/add", json={"numbers": [1]})
    assert response.status_code == 422

def test_malformed_json():
    """Test that malformed JSON is handled by the server (FastAPI default)."""
    # TestClient handles this slightly differently than a raw request, 
    # but we can simulate sending invalid data types.
    response = client.post("/add", content="invalid json")
    assert response.status_code == 422 # Or 400 depending on parser

def test_method_not_allowed():
    """Test that using the wrong HTTP method returns 405."""
    response = client.get("/add")
    assert response.status_code == 405
