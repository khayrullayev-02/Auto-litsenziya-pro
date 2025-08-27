import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_stats():
    response = client.get("/stats/")
    assert response.status_code == 200
    assert "licenses" in response.json()
    assert "inspections" in response.json()
    assert "payments" in response.json()

def test_export_stats():
    response = client.get("/stats/export")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/octet-stream"