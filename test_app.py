
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200

def test_drought_prediction():
    data = {
        "field_area_acres": 2,
        "crop_type": "Rice",
        "soil_moisture": 20,
        "temperature": 38,
        "humidity": 35,
        "rainfall": 1
    }

    response = client.post("/predict", json=data)

    assert response.status_code == 200
    assert response.json()["estimated_irrigation_litres"] > 0
    assert response.json()["unit"] == "litres"

def test_invalid_input():
    data = {
        "field_area_acres": -2,
        "crop_type": "Rice",
        "soil_moisture": 20,
        "temperature": 38,
        "humidity": 35,
        "rainfall": 1
    }

    response = client.post("/predict", json=data)
    assert response.status_code == 422
