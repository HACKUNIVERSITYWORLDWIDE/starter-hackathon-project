from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_reports_ok() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "SOCMIND API"


def test_openapi_documents_health() -> None:
    assert "/api/v1/health" in client.get("/openapi.json").json()["paths"]


def test_cors_allows_only_the_frontend() -> None:
    allowed = client.get("/api/v1/health", headers={"Origin": "http://localhost:3000"})
    blocked = client.get("/api/v1/health", headers={"Origin": "https://evil.example"})
    assert allowed.headers["access-control-allow-origin"] == "http://localhost:3000"
    assert "access-control-allow-origin" not in blocked.headers
