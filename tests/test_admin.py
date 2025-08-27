import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from models import Employee

client = TestClient(app)

def test_create_employee():
    db = SessionLocal()
    response = client.post(
        "/admin/employees",
        json={
            "full_name": "Test User",
            "role": "Haydovchi",
            "login": "testuser",
            "password": "testpass",
            "passport": "AB1234567",
            "phone": "+998901234567",
            "company_id": 1
        }
    )
    assert response.status_code == 200
    assert response.json()["login"] == "testuser"
    db.close()