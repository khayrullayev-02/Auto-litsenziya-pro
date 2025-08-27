import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from models import Vehicle

client = TestClient(app)

def test_create_vehicle():
    db = SessionLocal()
    response = client.post(
        "/vehicles/",
        json={
            "number": "01A123BC",
            "model": "Kamaz",
            "year": 2020,
            "insurance": "123456789",
            "engine_type": "Diesel",
            "mileage": 10000.0,
            "load_capacity": 15000.0,
            "axle_count": 4,
            "is_heavy": True,
            "company_id": 1
        }
    )
    assert response.status_code == 200
    assert response.json()["number"] == "01A123BC"
    db.close()

def test_get_vehicles():
    response = client.get("/vehicles/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)