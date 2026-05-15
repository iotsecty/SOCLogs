import pytest
from fastapi.testclient import TestClient

from main import app
from src.utils.log_generator import AttackScenarioGenerator


@pytest.fixture
def client():
    return TestClient(app)


class TestScenarioRoutes:
    def test_get_scenario_types(self, client):
        response = client.get("/api/logs/scenario/types")
        assert response.status_code == 200
        data = response.json()
        assert "types" in data
        types = data["types"]
        assert len(types) >= 7

    def test_invalid_scenario_type(self, client):
        response = client.post("/api/logs/scenario/invalid_type")
        assert response.status_code == 400
        assert "无效" in response.text

    def test_port_scan_scenario(self, client):
        response = client.post(
            "/api/logs/scenario/port_scan",
            params={"count": 1}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["scenario_type"] == AttackScenarioGenerator.PORT_SCAN

    def test_bruteforce_scenario(self, client):
        response = client.post(
            "/api/logs/scenario/bruteforce",
            params={"count": 1}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["scenario_type"] == AttackScenarioGenerator.BRUTEFORCE
