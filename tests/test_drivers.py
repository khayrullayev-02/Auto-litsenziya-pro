import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from models import Driver

client = TestClient(app)

def test_create_driver():
    db = SessionLocal()
    response = client.post(
        "/drivers/",
        json={
            "full_name": "Test Driver",
            "passport": "CD9876543",
            "experience": 5,
            "fines": "No fines",
            "phone": "+998912345678",
            "email": "test@driver.com"
        }
    )
    assert response.status_code == 200
    assert response.json()["full_name"] == "Test Driver"
    db.close()

def test_get_drivers():
    response = client.get("/drivers/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)