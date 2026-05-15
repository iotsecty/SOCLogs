import csv
import io
import json
import re
from datetime import datetime

from fastapi import APIRouter, HTTPException, Query, Request, UploadFile
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from src.core.logger import get_logger
from src.monitoring.metrics import metrics_collector
from src.schemas.log import GenerationRequest, LogTemplate
from src.storage.db_storage import storage
from src.utils.log_generator import AttackScenarioGenerator, LogGenerator, timestamp_context
from src.utils.transport import LogTransport

router = APIRouter()
logger = get_logger(__name__)


PLACEHOLDERS = [
    {"name": "timestamp", "category": "时间", "description": "ISO 时间戳", "example": "2026-05-14T10:30:00Z"},
    {"name": "timestamp_syslog", "category": "时间", "description": "Syslog 时间格式", "example": "May 14 10:30:00"},
    {"name": "timestamp_mysql", "category": "时间", "description": "数据库常用时间格式", "example": "2026-05-14 10:30:00"},
    {"name": "uuid", "category": "标识", "description": "随机 UUID", "example": "550e8400-e29b-41d4-a716-446655440000"},
    {"name": "trace_id", "category": "标识", "description": "链路追踪 ID", "example": "4bf92f3577b34da6a3ce929d0e0e4736"},
    {"name": "session_id", "category": "标识", "description": "会话 ID", "example": "sess-a8f31d"},
    {"name": "span_id", "category": "标识", "description": "链路 span ID", "example": "00f067aa0ba902b7"},
    {"name": "ip", "category": "网络", "description": "随机 IP 地址", "example": "192.168.1.100"},
    {"name": "hostname", "category": "网络", "description": "主机名", "example": "host-01"},
    {"name": "mac", "category": "网络", "description": "MAC 地址", "example": "00:1A:2B:3C:4D:5E"},
    {"name": "user", "category": "身份", "description": "随机用户名", "example": "admin"},
    {"name": "app", "category": "应用", "description": "应用名称", "example": "auth-service"},
    {"name": "process", "category": "应用", "description": "进程名称", "example": "nginx"},
    {"name": "service", "category": "应用", "description": "服务名称", "example": "payment-api"},
    {"name": "action", "category": "行为", "description": "通用动作", "example": "login"},
    {"name": "status", "category": "行为", "description": "状态值", "example": "success"},
    {"name": "level", "category": "日志", "description": "日志级别", "example": "ERROR"},
    {"name": "error_code", "category": "日志", "description": "错误码", "example": "E1001"},
    {"name": "error_message", "category": "日志", "description": "错误消息", "example": "Connection timed out"},
    {"name": "attack_type", "category": "安全", "description": "攻击类型", "example": "bruteforce"},
    {"name": "device_action", "category": "安全", "description": "设备动作", "example": "deny"},
    {"name": "http_method", "category": "HTTP", "description": "HTTP 方法", "example": "POST"},
    {"name": "http_path", "category": "HTTP", "description": "HTTP 路径", "example": "/api/login"},
    {"name": "http_request", "category": "HTTP", "description": "HTTP 请求行", "example": "GET /index.html HTTP/1.1"},
    {"name": "http_referer", "category": "HTTP", "description": "HTTP Referer", "example": "https://example.com"},
    {"name": "user_agent", "category": "HTTP", "description": "User-Agent", "example": "Mozilla/5.0"},
    {"name": "sql_query", "category": "数据库", "description": "SQL 查询", "example": "SELECT * FROM users"},
    {"name": "sql_table", "category": "数据库", "description": "SQL 表名", "example": "users"},
    {"name": "sql_column", "category": "数据库", "description": "SQL 字段名", "example": "user_id"},
    {"name": "random_str", "category": "随机", "description": "随机字符串", "example": "abc123"},
    {"name": "random_num", "category": "随机", "description": "随机端口/数字", "example": "443"},
    {"name": "random_status", "category": "随机", "description": "随机 HTTP 状态码", "example": "200"},
    {"name": "random_float", "category": "随机", "description": "随机浮点数", "example": "0.132"},
]

PLACEHOLDER_NAMES = {item["name"] for item in PLACEHOLDERS}


class TemplateValidationRequest(BaseModel):
    template: str
    log_type: str = "syslog"


def _extract_placeholders(template: str) -> list[str]:
    return sorted(set(re.findall(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}", template or "")))


@router.get("/templates", response_model=list[LogTemplate])
def get_all_templates():
    return storage.get_all_templates()


@router.get("/placeholders")
def get_placeholders():
    categories: dict[str, list[dict]] = {}
    for item in PLACEHOLDERS:
        categories.setdefault(item["category"], []).append(item)
    return {"total": len(PLACEHOLDERS), "placeholders": PLACEHOLDERS, "categories": categories}


@router.post("/templates/validate")
def validate_template(request: TemplateValidationRequest):
    placeholders = _extract_placeholders(request.template)
    unknown = [name for name in placeholders if name not in PLACEHOLDER_NAMES and not name.startswith("random_int_")]
    errors = []
    warnings = []

    if not request.template.strip():
        errors.append("模板内容不能为空")

    if request.log_type in {"json", "gelf"}:
        probe = request.template
        for name in placeholders:
            probe = probe.replace("{" + name + "}", "value")
        try:
            json.loads(probe)
        except json.JSONDecodeError as exc:
            errors.append(f"JSON格式校验失败: {exc.msg}")
    elif request.log_type == "rfc5424" and not request.template.strip().startswith("<"):
        warnings.append("RFC5424 通常以 PRI 字段 '<数字>' 开头")
    elif request.log_type == "cef" and "CEF:" not in request.template:
        warnings.append("CEF 模板通常包含 CEF: 前缀")
    elif request.log_type == "leef" and "LEEF:" not in request.template:
        warnings.append("LEEF 模板通常包含 LEEF: 前缀")
    elif request.log_type == "kvp" and "=" not in request.template:
        warnings.append("KVP 模板通常包含 key=value 字段")
    elif request.log_type == "apache_clf" and '"' not in request.template:
        warnings.append("CLF/Combined Log 模板通常包含带引号的请求行")

    if unknown:
        warnings.append(f"存在 {len(unknown)} 个未识别占位符")

    return {
        "valid": not errors,
        "placeholders": placeholders,
        "unknown_placeholders": unknown,
        "errors": errors,
        "warnings": warnings,
    }


@router.get("/templates/{template_id}/versions")
def get_template_versions(template_id: str):
    if not storage.get_template(template_id):
        raise HTTPException(status_code=404, detail="模板不存在")
    return {"versions": storage.get_template_versions(template_id)}


@router.post("/templates/versions/{version_id}/restore", response_model=LogTemplate)
def restore_template_version(version_id: str):
    template = storage.restore_template_version(version_id)
    if not template:
        raise HTTPException(status_code=404, detail="模板版本不存在")
    return template

@router.get("/templates/export/all")
def export_all_templates():
    templates = storage.get_all_templates()
    data = [t.model_dump(mode='json') for t in templates]
    return StreamingResponse(
        iter([json.dumps(data, ensure_ascii=False, indent=2)]),
        media_type="application/json",
        headers={"Content-Disposition": f"attachment; filename=templates_export_{len(data)}.json"}
    )

@router.post("/templates/import")
async def import_templates(request: Request):
    form = await request.form()
    file: UploadFile = form.get("file")
    if not file:
        raise HTTPException(status_code=400, detail="请上传JSON文件")
    content = await file.read()
    try:
        templates_data = json.loads(content)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="无效的JSON格式")
    if not isinstance(templates_data, list):
        raise HTTPException(status_code=400, detail="JSON格式错误：期望模板数组")
    imported = 0
    skipped = 0
    for item in templates_data:
        try:
            template = LogTemplate(**item)
            existing = storage.get_template(template.id)
            if existing:
                skipped += 1
                continue
            storage.save_template(template)
            imported += 1
        except Exception:
            skipped += 1
    return {"message": "导入完成", "imported": imported, "skipped": skipped}

@router.get("/templates/{template_id}", response_model=LogTemplate)
def get_template(template_id: str):
    template = storage.get_template(template_id)
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")
    return template

@router.post("/templates", response_model=LogTemplate)
def create_template(template: LogTemplate):
    return storage.save_template(template)

@router.put("/templates/{template_id}", response_model=LogTemplate)
def update_template(template_id: str, template: LogTemplate):
    existing = storage.get_template(template_id)
    if not existing:
        raise HTTPException(status_code=404, detail="模板不存在")
    template.id = template_id
    return storage.save_template(template)

@router.delete("/templates/{template_id}")
def delete_template(template_id: str):
    success = storage.delete_template(template_id)
    if not success:
        raise HTTPException(status_code=404, detail="模板不存在")
    return {"message": "删除成功"}

@router.post("/generate")
def generate_logs(request: GenerationRequest):
    generator = LogGenerator()
    all_logs = []

    for template_id in request.template_ids:
        template = storage.get_template(template_id)
        if not template:
            raise HTTPException(status_code=404, detail=f"模板 {template_id} 不存在")

        logs = generator.generate_batch_logs(template, request.count)
        all_logs.extend(logs)

    metrics_collector.record_log_generated(len(all_logs))
    return {"logs": all_logs, "count": len(all_logs)}

@router.post("/send")
async def send_logs(request: GenerationRequest):
    transport_config = storage.get_transport(request.transport_id)
    if not transport_config:
        raise HTTPException(status_code=404, detail="输出配置不存在")

    generator = LogGenerator()
    transport = LogTransport(transport_config)
    all_log_contents = []
    generated_logs = []

    for template_id in request.template_ids:
        template = storage.get_template(template_id)
        if not template:
            raise HTTPException(status_code=404, detail=f"模板 {template_id} 不存在")

        logs = generator.generate_batch_logs(template, request.count)
        all_log_contents.extend([log["content"] for log in logs])
        generated_logs.extend([{"template_id": template_id, "content": log["content"], "level": template.level.value, "device_type": template.device_type.value} for log in logs])

    results = await transport.send_concurrent(all_log_contents, request.concurrent)

    metrics_collector.record_log_generated(len(all_log_contents))
    metrics_collector.record_log_sent(results["success"])

    if results["success"] == results["total"]:
        per_status = "success"
    elif results["failed"] == results["total"]:
        per_status = "failed"
    else:
        per_status = "partial"

    for log in generated_logs:
        storage.save_sent_log(
            template_id=log["template_id"],
            transport_id=request.transport_id,
            content=log["content"],
            level=log["level"],
            device_type=log["device_type"],
            status=per_status
        )

    return {
        "total_generated": len(all_log_contents),
        "total_sent": results["success"],
        "failed": results["failed"],
        "transport": transport_config.name
    }

@router.post("/preview/{template_id}")
def preview_log(template_id: str, count: int = 5):
    template = storage.get_template(template_id)
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")

    generator = LogGenerator()
    logs = generator.generate_batch_logs(template, count)
    return {"logs": logs}

@router.post("/preview/timestamp-context")
def preview_with_timestamp_context(
    template_id: str,
    count: int = 5,
    use_utc: bool = Query(default=True),
    base_timestamp: str | None = None
):
    """在统一时间戳上下文中预览日志"""
    from datetime import datetime

    template = storage.get_template(template_id)
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")

    timestamp = None
    if base_timestamp:
        try:
            timestamp = datetime.fromisoformat(base_timestamp.replace('Z', '+00:00'))
        except ValueError:
            raise HTTPException(status_code=400, detail="无效的时间戳格式")

    generator = LogGenerator()

    with timestamp_context(timestamp=timestamp, use_utc=use_utc):
        logs = generator.generate_batch_logs(template, count)

    return {"logs": logs, "timestamp_context": {"use_utc": use_utc, "base_timestamp": timestamp.isoformat() if timestamp else "now"}}

@router.get("/scenario/profiles")
def get_scenario_profiles():
    return {
        "profiles": [
            {"id": "attack_chain", "name": "攻击链路", "description": "端口扫描、暴力破解、漏洞利用和横向移动组合", "scenario_types": ["port_scan", "bruteforce", "exploit", "lateral_movement"]},
            {"id": "business_peak", "name": "业务高峰", "description": "高频 Web、数据库和应用访问日志", "scenario_types": ["normal_traffic"]},
            {"id": "anomaly_burst", "name": "异常突增", "description": "短时间错误、告警和安全事件增多", "scenario_types": ["exploit", "data_exfiltration"]},
            {"id": "login_storm", "name": "登录风暴", "description": "集中登录失败、认证失败和暴力破解事件", "scenario_types": ["bruteforce"]},
        ]
    }


@router.post("/scenario/{scenario_type}")
def generate_attack_scenario(
    scenario_type: str,
    target_ip: str | None = None,
    count: int = Query(default=1, ge=1, le=100)
):
    """生成攻击场景日志"""
    valid_types = [
        AttackScenarioGenerator.PORT_SCAN,
        AttackScenarioGenerator.BRUTEFORCE,
        AttackScenarioGenerator.EXPLOIT,
        AttackScenarioGenerator.BACKDOOR,
        AttackScenarioGenerator.DATA_EXFILTRATION,
        AttackScenarioGenerator.LATERAL_MOVEMENT,
        AttackScenarioGenerator.PRIVILEGE_ESCALATION
    ]

    if scenario_type not in valid_types:
        raise HTTPException(
            status_code=400,
            detail=f"无效的攻击场景类型。可选类型: {', '.join(valid_types)}"
        )

    generator = LogGenerator()
    all_logs = []

    for _ in range(count):
        logs = generator.generate_attack_scenario(scenario_type, target_ip)
        all_logs.extend(logs)

    return {
        "scenario_type": scenario_type,
        "count": len(all_logs),
        "logs": all_logs
    }

@router.get("/scenario/types")
def get_scenario_types():
    """获取所有可用的攻击场景类型"""
    return {
        "types": [
            {
                "type": AttackScenarioGenerator.PORT_SCAN,
                "name": "Port Scan",
                "description": "端口扫描攻击场景"
            },
            {
                "type": AttackScenarioGenerator.BRUTEFORCE,
                "name": "Bruteforce",
                "description": "暴力破解攻击场景"
            },
            {
                "type": AttackScenarioGenerator.EXPLOIT,
                "name": "Exploit",
                "description": "漏洞利用攻击场景"
            },
            {
                "type": AttackScenarioGenerator.BACKDOOR,
                "name": "Backdoor",
                "description": "后门安装攻击场景"
            },
            {
                "type": AttackScenarioGenerator.DATA_EXFILTRATION,
                "name": "Data Exfiltration",
                "description": "数据外泄攻击场景"
            },
            {
                "type": AttackScenarioGenerator.LATERAL_MOVEMENT,
                "name": "Lateral Movement",
                "description": "横向移动攻击场景"
            },
            {
                "type": AttackScenarioGenerator.PRIVILEGE_ESCALATION,
                "name": "Privilege Escalation",
                "description": "权限提升攻击场景"
            }
        ]
    }

@router.get("/correlation/enable")
def enable_correlation():
    """启用日志关联功能"""
    generator = LogGenerator()
    generator.enable_correlation()
    return {
        "correlation_enabled": True,
        "trace_id": generator.correlation_context.trace_id,
        "session_id": generator.correlation_context.session_id
    }

@router.get("/correlation/disable")
def disable_correlation():
    """禁用日志关联功能"""
    generator = LogGenerator()
    generator.disable_correlation()
    return {"correlation_enabled": False}

@router.get("/history")
def get_sent_logs(
    limit: int = Query(default=100, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
    template_id: str | None = None,
    transport_id: str | None = None,
    level: str | None = None,
    status: str | None = None,
    start_time: str | None = None,
    end_time: str | None = None,
    search_keyword: str | None = None
):
    """获取发送日志历史（支持高级搜索和分页）"""
    return storage.get_sent_logs(
        limit=limit,
        offset=offset,
        template_id=template_id,
        transport_id=transport_id,
        level=level,
        status=status,
        start_time=start_time,
        end_time=end_time,
        search_keyword=search_keyword
    )


@router.get("/history/export")
def export_sent_logs(
    format: str = Query(default="json", pattern="^(json|csv)$"),
    limit: int = Query(default=1000, ge=1, le=10000),
    template_id: str | None = None,
    level: str | None = None,
    start_time: str | None = None,
    end_time: str | None = None
):
    """导出发送日志历史（支持JSON和CSV格式）"""
    result = storage.get_sent_logs(
        limit=limit,
        offset=0,
        template_id=template_id,
        level=level,
        start_time=start_time,
        end_time=end_time
    )

    logs = result["data"]

    if format == "csv":
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=["id", "template_id", "transport_id", "content", "level", "device_type", "status", "sent_at"])
        writer.writeheader()
        writer.writerows(logs)
        output.seek(0)
        return StreamingResponse(
            iter([output.getvalue()]),
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename=logs_export_{len(logs)}.csv"}
        )
    else:
        return StreamingResponse(
            iter([json.dumps(logs, ensure_ascii=False)]),
            media_type="application/json",
            headers={"Content-Disposition": f"attachment; filename=logs_export_{len(logs)}.json"}
        )


@router.get("/history/template/{template_id}")
def get_sent_logs_by_template(template_id: str, limit: int = 100):
    return storage.get_sent_logs_by_template(template_id, limit=limit)

@router.post("/cleanup")
def cleanup_old_logs(
    log_retention: int = Query(default=30, ge=1, le=365),
    test_retention: int = Query(default=90, ge=1, le=365)
):
    result = storage.run_cleanup(
        log_retention=log_retention,
        test_retention=test_retention
    )
    storage.add_audit_log("data.cleanup", "logs", None, "清理历史数据", result)
    return {"message": "清理完成", **result}

@router.get("/stats")
def get_log_stats():
    templates_count = len(storage.get_all_templates())
    transports_count = len(storage.get_all_transports())
    sent_logs_result = storage.get_sent_logs(limit=0)
    sent_logs_count = sent_logs_result["total"]
    scheduled_count = len(storage.get_all_scheduled_tasks())

    return {
        "templates": templates_count,
        "transports": transports_count,
        "sent_logs": sent_logs_count,
        "scheduled_tasks": scheduled_count
    }


@router.get("/observability")
def get_observability_summary():
    metrics = metrics_collector.get_metrics()
    recent = storage.get_sent_logs(limit=20)
    failed_recent = [item for item in recent["data"] if item["status"] not in {"success", "sent"}]
    total_recent = len(recent["data"])
    failure_rate = round((len(failed_recent) / total_recent) * 100, 2) if total_recent else 0.0
    transports = storage.get_all_transports()
    scheduled_tasks = storage.get_all_scheduled_tasks()
    send_tasks = storage.get_all_send_tasks()
    running_statuses = {"running", "sending"}

    return {
        "logs_per_second": metrics.get("logs_per_second", 0),
        "requests_per_second": metrics.get("requests_per_second", 0),
        "failure_rate": failure_rate,
        "recent_errors": failed_recent[:5],
        "transport_status": [
            {
                "id": transport.id,
                "name": transport.name,
                "protocol": transport.protocol.value,
                "target": f"{transport.host}:{transport.port}",
                "enabled": transport.enabled,
            }
            for transport in transports
        ],
        "task_status": {
            "scheduled_total": len(scheduled_tasks),
            "send_total": len(send_tasks),
            "running": sum(1 for task in scheduled_tasks if task.get("status") in running_statuses)
            + sum(1 for task in send_tasks if task.status in running_statuses),
            "failed": sum(1 for task in send_tasks if task.failed_count > 0),
        },
        "updated_at": datetime.now().isoformat(),
    }
