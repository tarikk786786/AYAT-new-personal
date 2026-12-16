"""Comprehensive End-to-End Automated Verification Suite for AYAT."""

from ayat.recovery.doctor import AyatDoctor, DoctorReport
from ayat.api.server import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_ayat_doctor_diagnostics():
    report: DoctorReport = AyatDoctor.run_diagnostics()
    assert report.python_version is not None
    assert report.sqlite_fts5_available is True
    assert report.database_ok is True
    assert report.all_passed is True

def test_api_dashboard_and_health():
    res_home = client.get("/")
    assert res_home.status_code == 200
    assert "AYAT — Personal Intelligence Control Center" in res_home.text

    res_health = client.get("/v1/health")
    assert res_health.status_code == 200
    assert res_health.json()["status"] == "healthy"

def test_openjarvis_openai_compatibility():
    res_models = client.get("/v1/models")
    assert res_models.status_code == 200
    data = res_models.json()
    assert len(data["data"]) >= 2

    res_chat = client.post("/v1/chat/completions", json={
        "messages": [{"role": "user", "content": "Hello AYAT"}]
    })
    assert res_chat.status_code == 200
    chat_data = res_chat.json()
    assert "choices" in chat_data
    assert "AYAT" in chat_data["choices"][0]["message"]["content"]
