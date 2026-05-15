
import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    return TestClient(app)


class TestSchedulerRoutes:
    def test_create_scheduled_task_missing_template(self, client):
        response = client.post("/api/scheduler/tasks", json={
            "name": "test_task",
            "template_id": "nonexistent",
            "transport_id": "nonexistent",
            "interval_seconds": 60,
            "count_per_run": 1
        })
        assert response.status_code == 400
        assert "模板不存在" in response.text

    def test_get_tasks_empty(self, client):
        response = client.get("/api/scheduler/tasks")
        assert response.status_code == 200
        tasks = response.json()
        assert isinstance(tasks, list)

    def test_get_nonexistent_task(self, client):
        response = client.get("/api/scheduler/tasks/nonexistent")
        assert response.status_code == 404
        assert "任务不存在" in response.text

    def test_scheduler_status_endpoint(self, client):
        response = client.get("/api/scheduler/tasks/status")
        assert response.status_code in (200, 404)
