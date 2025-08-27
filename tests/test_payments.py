import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from models import Vehicle, Payment

client = TestClient(app)

def test_create_payment():
    db = SessionLocal()
    vehicle = Vehicle(number="03C789EF", model="MAN", year=2021, insurance="456789123", engine_type="Diesel", mileage=20000.0, company_id=1)
    db.add(vehicle)
    db.commit()
    response = client.post(
        "/payments/",
        json={
            "vehicle_id": vehicle.id,
            "amount": 500000.0,
            "payment_type": "license",
            "token": "test_token_123"
        }
    )
    assert response.status_code == 200
    assert response.json()["amount"] == 500000.0
    assert response.json()["status"] == "pending"
    db.close()

def test_confirm_payment():
    db = SessionLocal()
    payment = db.query(Payment).first()
    response = client.post(f"/payments/confirm/{payment.id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Payment confirmed"
    db.close()