"""Tests for AYAT FastAPI server, Control Center settings, and dashboard."""

from fastapi.testclient import TestClient
from ayat.api.server import app

client = TestClient(app)

def test_dashboard():
    response = client.get("/")
    assert response.status_code == 200
    assert "AYAT — Personal Intelligence Control Center" in response.text

def test_health():
    response = client.get("/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "ayat-runtime"}

def test_settings_catalog_and_persona():
    res_cat = client.get("/v1/settings/catalog")
    assert res_cat.status_code == 200
    assert res_cat.json()["total_controls"] == 125

    res_per = client.get("/v1/persona")
    assert res_per.status_code == 200
    assert res_per.json()["persona"]["name"] == "Ayat"
