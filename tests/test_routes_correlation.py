import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    return TestClient(app)


class TestCorrelationRoutes:
    def test_enable_correlation(self, client):
        response = client.get("/api/logs/correlation/enable")
        assert response.status_code == 200
        data = response.json()
        assert data["correlation_enabled"] is True
        assert "trace_id" in data
        assert "session_id" in data

    def test_disable_correlation(self, client):
        response = client.get("/api/logs/correlation/disable")
        assert response.status_code == 200
        data = response.json()
        assert data["correlation_enabled"] is False

    def test_correlation_toggle(self, client):
        client.get("/api/logs/correlation/enable")
        disable_resp = client.get("/api/logs/correlation/disable")
        assert disable_resp.json()["correlation_enabled"] is False
