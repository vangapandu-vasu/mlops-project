from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_predict():
    r = client.post("/predict", json={"features": [5.1, 3.5, 1.4, 0.2]})
    assert r.status_code == 200
    assert r.json()["class"] == 0
