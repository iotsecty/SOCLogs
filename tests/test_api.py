import uuid

import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    return TestClient(app)

class TestAPI:
    def test_root_endpoint(self, client):
        response = client.get("/")
        assert response.status_code == 200
        assert "日志测试系统" in response.text

    def test_get_templates(self, client):
        response = client.get("/api/logs/templates")
        assert response.status_code == 200
        templates = response.json()
        assert isinstance(templates, list)
        assert len(templates) > 0

    def test_get_transports(self, client):
        response = client.get("/api/config/transports")
        assert response.status_code == 200
        transports = response.json()
        assert isinstance(transports, list)
        assert len(transports) > 0

    def test_create_template(self, client):
        unique_name = f"Test Template {uuid.uuid4().hex[:8]}"
        new_template = {
            "name": unique_name,
            "log_type": "syslog",
            "device_type": "server",
            "level": "INFO",
            "template": "{timestamp_syslog} {hostname} test message",
            "description": "Test template",
            "fields": {},
            "enabled": True
        }
        response = client.post("/api/logs/templates", json=new_template)
        assert response.status_code == 200
        template = response.json()
        assert template["id"] is not None
        assert template["name"] == unique_name

    def test_create_transport(self, client):
        unique_name = f"Test Transport {uuid.uuid4().hex[:8]}"
        new_transport = {
            "name": unique_name,
            "protocol": "udp",
            "host": "192.168.1.100",
            "port": 514,
            "timeout": 10,
            "buffer_size": 4096,
            "enabled": True
        }
        response = client.post("/api/config/transports", json=new_transport)
        assert response.status_code == 200
        transport = response.json()
        assert transport["id"] is not None
        assert transport["name"] == unique_name

    def test_get_sent_logs_history(self, client):
        response = client.get("/api/logs/history")
        assert response.status_code == 200
        result = response.json()
        assert "total" in result
        assert "data" in result
        assert isinstance(result["data"], list)
