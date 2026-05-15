import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    return TestClient(app)


class TestModuleRoutes:
    def test_get_module_tree(self, client):
        response = client.get("/api/modules/tree")
        assert response.status_code == 200
        data = response.json()
        assert "modules" in data
        assert isinstance(data["modules"], list)

    def test_get_module_stats(self, client):
        response = client.get("/api/modules/stats")
        assert response.status_code == 200
        data = response.json()
        assert "total_modules" in data

    def test_get_all_modules(self, client):
        response = client.get("/api/modules")
        assert response.status_code == 200
        data = response.json()
        assert "modules" in data

    def test_get_module_codes(self, client):
        response = client.get("/api/modules/codes")
        assert response.status_code == 200
        data = response.json()
        assert "modules" in data

    def test_get_nonexistent_module(self, client):
        response = client.get("/api/modules/nonexistent_code")
        assert response.status_code == 404
        assert "模块不存在" in response.text

    def test_get_module_templates_nonexistent(self, client):
        response = client.get("/api/modules/nonexistent/templates")
        assert response.status_code == 200
        data = response.json()
        assert data["templates"] == []
