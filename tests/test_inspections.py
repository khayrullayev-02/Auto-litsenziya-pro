import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from models import Inspection, Vehicle

client = TestClient(app)

def test_create_inspection():
    db = SessionLocal()
    vehicle = Vehicle(number="05E345HI", model="Scania", year=2023, insurance="012345678", engine_type="Diesel", mileage=40000.0, company_id=1)
    db.add(vehicle)
    db.commit()
    response = client.post(
        "/inspections/",
        json={
            "vehicle_id": vehicle.id,
            "type": "technical",
            "status": "pass",
            "details": "Brakes OK"
        }
    )
    assert response.status_code == 200
    assert response.json()["status"] == "pass"
    db.close()

def test_get_inspections():
    response = client.get("/inspections/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)