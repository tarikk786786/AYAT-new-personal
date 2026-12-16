"""Tests for AYAT FastAPI server and dashboard."""

from fastapi.testclient import TestClient
from ayat.api.server import app

client = TestClient(app)

def test_dashboard():
    response = client.get("/")
    assert response.status_code == 200
    assert "AYAT Personal Intelligence" in response.text

def test_health():
    response = client.get("/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "ayat-runtime"}
