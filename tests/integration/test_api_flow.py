import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    return TestClient(app)


class TestAPIIntegrationFlow:
    def test_full_flow_template_crud(self, client):
        templates_resp = client.get("/api/logs/templates")
        assert templates_resp.status_code == 200

        new_template = {
            "name": "Integration Test Template",
            "log_type": "syslog",
            "device_type": "server",
            "level": "INFO",
            "template": "{timestamp_syslog} {hostname} integration test",
            "description": "Integration test",
            "fields": {},
            "enabled": True
        }
        create_resp = client.post("/api/logs/templates", json=new_template)
        assert create_resp.status_code == 200
        template_id = create_resp.json()["id"]

        get_resp = client.get(f"/api/logs/templates/{template_id}")
        assert get_resp.status_code == 200
        assert get_resp.json()["name"] == "Integration Test Template"

        delete_resp = client.delete(f"/api/logs/templates/{template_id}")
        assert delete_resp.status_code == 200

        verify_resp = client.get(f"/api/logs/templates/{template_id}")
        assert verify_resp.status_code == 404

    def test_full_flow_transport_crud(self, client):
        transports_resp = client.get("/api/config/transports")
        assert transports_resp.status_code == 200

        new_transport = {
            "name": "Integration Test Transport",
            "protocol": "udp",
            "host": "10.0.0.1",
            "port": 9999,
            "timeout": 5,
            "buffer_size": 2048,
            "enabled": True
        }
        create_resp = client.post("/api/config/transports", json=new_transport)
        assert create_resp.status_code == 200
        transport_id = create_resp.json()["id"]

        update_resp = client.put(f"/api/config/transports/{transport_id}",
            json={**new_transport, "port": 8888, "name": "Integration Test Transport"})
        assert update_resp.status_code == 200
        assert update_resp.json()["port"] == 8888

        delete_resp = client.delete(f"/api/config/transports/{transport_id}")
        assert delete_resp.status_code == 200

    def test_get_stats(self, client):
        resp = client.get("/api/logs/stats")
        assert resp.status_code == 200
        data = resp.json()
        assert "templates" in data
        assert "transports" in data
        assert "sent_logs" in data

    def test_history_endpoint(self, client):
        resp = client.get("/api/logs/history")
        assert resp.status_code == 200
        data = resp.json()
        assert "total" in data
        assert "data" in data
        assert "offset" in data
        assert "limit" in data

    def test_module_endpoints(self, client):
        resp = client.get("/api/modules/tree")
        assert resp.status_code == 200
        data = resp.json()
        assert "modules" in data

    def test_scheduler_endpoints(self, client):
        resp = client.get("/api/scheduler/tasks/status")
        assert resp.status_code == 200
        data = resp.json()
        assert "running" in data
