import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from models import Putyovka, Vehicle, Driver

client = TestClient(app)

def test_create_putyovka():
    db = SessionLocal()
    vehicle = Vehicle(number="04D012FG", model="Volvo", year=2022, insurance="789012345", engine_type="Diesel", mileage=30000.0, company_id=1)
    driver = Driver(full_name="Test Driver 2", passport="EF4567890", experience=10, phone="+998923456789")
    db.add(vehicle)
    db.add(driver)
    db.commit()
    response = client.post(
        "/putyovkas/",
        json={
            "vehicle_id": vehicle.id,
            "driver_id": driver.id,
            "qr_code": "temp_qr"
        }
    )
    assert response.status_code == 200
    assert "qr_code" in response.json()
    db.close()