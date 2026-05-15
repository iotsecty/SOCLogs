from fastapi.testclient import TestClient
import uuid

from main import app


client = TestClient(app)


def test_placeholders_endpoint():
    response = client.get("/api/logs/placeholders")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] > 0
    assert "时间" in data["categories"]
    assert any(item["name"] == "timestamp" for item in data["placeholders"])


def test_template_validate_endpoint():
    response = client.post(
        "/api/logs/templates/validate",
        json={"log_type": "json", "template": '{"time":"{timestamp}","ip":"{ip}"}'},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["valid"] is True
    assert data["unknown_placeholders"] == []


def test_template_validate_reports_unknown_placeholder():
    response = client.post(
        "/api/logs/templates/validate",
        json={"log_type": "syslog", "template": "{timestamp_syslog} {not_known} msg"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["valid"] is True
    assert "not_known" in data["unknown_placeholders"]


def test_observability_endpoint():
    response = client.get("/api/logs/observability")
    assert response.status_code == 200
    data = response.json()
    assert "logs_per_second" in data
    assert "task_status" in data
    assert "transport_status" in data


def test_config_governance_and_app_info():
    info_response = client.get("/api/config/app-info")
    assert info_response.status_code == 200
    assert info_response.json()["version"] == "1.3.0"

    governance_response = client.get("/api/config/governance")
    assert governance_response.status_code == 200
    data = governance_response.json()
    assert "retention" in data
    assert "backup" in data


def test_task_overview_endpoint():
    response = client.get("/api/scheduler/tasks/overview")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "tasks" in data
    assert isinstance(data["tasks"], list)


def test_template_versions_and_audit_endpoint():
    unique_name = f"Version Test Template {uuid.uuid4().hex[:8]}"
    template_payload = {
        "name": unique_name,
        "log_type": "syslog",
        "device_type": "server",
        "level": "INFO",
        "template": "{timestamp_syslog} {hostname} version test",
        "description": "version test",
        "fields": {},
        "enabled": True,
    }
    create_response = client.post("/api/logs/templates", json=template_payload)
    assert create_response.status_code == 200
    template = create_response.json()

    template_payload["template"] = "{timestamp_syslog} {hostname} version test updated"
    update_response = client.put(f"/api/logs/templates/{template['id']}", json=template_payload)
    assert update_response.status_code == 200

    versions_response = client.get(f"/api/logs/templates/{template['id']}/versions")
    assert versions_response.status_code == 200
    versions = versions_response.json()["versions"]
    assert len(versions) >= 1

    audit_response = client.get("/api/config/audit")
    assert audit_response.status_code == 200
    assert "data" in audit_response.json()


def test_unified_http_error_shape():
    response = client.get("/api/logs/templates/not-exists")
    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert "error" in data
    assert "code" in data


def test_scenario_profiles_endpoint():
    response = client.get("/api/logs/scenario/profiles")
    assert response.status_code == 200
    data = response.json()
    assert len(data["profiles"]) >= 1
