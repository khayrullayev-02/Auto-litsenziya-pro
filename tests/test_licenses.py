import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from models import License, Vehicle

client = TestClient(app)

def test_create_license():
    db = SessionLocal()
    # Test avtomobil qo'shish
    vehicle = Vehicle(number="02B456CD", model="GAZ", year=2019, insurance="987654321", engine_type="Petrol", mileage=5000.0, company_id=1)
    db.add(vehicle)
    db.commit()
    response = client.post(
        "/licenses/",
        json={"vehicle_id": vehicle.id, "expiry_date": "2026-01-01T00:00:00", "mygovuz_ref": "test_ref"}
    )
    assert response.status_code == 200
    assert response.json()["mygovuz_ref"] == "test_ref"
    db.close()