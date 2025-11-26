from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_add_endpoint():
    response = client.post("/add", json={"numbers": [1, 2, 3]})
    assert response.status_code == 200
    assert response.json()["result"] == "6"
    assert response.json()["count"] == 3

def test_add_endpoint_validation_error():
    response = client.post("/add", json={"numbers": [1, "invalid"]})
    assert response.status_code == 400

def test_batch_add_endpoint():
    response = client.post("/add/batch", json={
        "batches": [
            {"numbers": [1, 2]},
            {"numbers": [3, 4]}
        ]
    })
    assert response.status_code == 200
    results = response.json()["results"]
    assert len(results) == 2
    assert results[0]["result"] == "3"
    assert results[1]["result"] == "7"
