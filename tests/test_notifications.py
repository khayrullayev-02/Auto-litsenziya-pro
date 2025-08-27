import pytest
from fastapi.testclient import TestClient
from main import app
from database import SessionLocal
from models import Notification, Employee

client = TestClient(app)

def test_create_notification():
    db = SessionLocal()
    employee = Employee(full_name="Test Employee", role="Admin", login="testadmin", password="hashedpass", passport="GH1234567", phone="+998934567890", company_id=1)
    db.add(employee)
    db.commit()
    response = client.post(
        "/notifications/",
        json={
            "recipient_id": employee.id,
            "message": "Test notification",
            "channel": "sms"
        }
    )
    assert response.status_code == 200
    assert response.json()["message"] == "Test notification"
    db.close()