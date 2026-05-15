
import shutil
import sqlite3
from pathlib import Path

from fastapi import APIRouter, HTTPException, Query, Request, UploadFile
from fastapi.responses import FileResponse

from src.schemas.log import LogGenerationRule, TransportConfig
from src.config.settings import settings
from src.storage.db_storage import storage

router = APIRouter()


@router.get("/app-info")
def get_app_info():
    return {
        "app_name": settings.app_name,
        "version": settings.app_version,
        "auth_enabled": settings.auth_enabled,
        "supported_protocols": ["tcp", "udp"],
        "supported_log_types": ["syslog", "rfc5424", "windows_event", "json", "cef", "leef", "kvp", "gelf", "apache_clf"],
    }


@router.get("/governance")
def get_governance_status():
    backup_count = 0
    latest_backup = None
    if BACKUP_DIR.exists():
        backups = sorted(BACKUP_DIR.glob("*.db"), key=lambda path: path.stat().st_mtime, reverse=True)
        backup_count = len(backups)
        latest_backup = backups[0].name if backups else None

    return {
        "retention": {
            "log_retention_days": settings.log_retention_days,
            "test_result_retention_days": settings.test_result_retention_days,
            "auto_cleanup_enabled": settings.auto_cleanup_enabled,
            "auto_cleanup_interval_hours": settings.auto_cleanup_interval_hours,
        },
        "backup": {
            "backup_count": backup_count,
            "latest_backup": latest_backup,
            "database_exists": DB_PATH.exists(),
        },
        "export_limits": {
            "history_export_max": 10000,
            "history_query_max": 1000,
        },
        "template_versioning": {
            "enabled": False,
            "mode": "planned",
        },
    }


@router.get("/audit")
def get_audit_logs(
    limit: int = Query(default=100, ge=1, le=1000),
    offset: int = Query(default=0, ge=0),
):
    return storage.get_audit_logs(limit=limit, offset=offset)

@router.get("/transports", response_model=list[TransportConfig])
def get_all_transports():
    return storage.get_all_transports()

@router.get("/transports/{transport_id}", response_model=TransportConfig)
def get_transport(transport_id: str):
    transport = storage.get_transport(transport_id)
    if not transport:
        raise HTTPException(status_code=404, detail="输出配置不存在")
    return transport

@router.post("/transports", response_model=TransportConfig)
def create_transport(transport: TransportConfig):
    return storage.save_transport(transport)

@router.put("/transports/{transport_id}", response_model=TransportConfig)
def update_transport(transport_id: str, transport: TransportConfig):
    existing = storage.get_transport(transport_id)
    if not existing:
        raise HTTPException(status_code=404, detail="输出配置不存在")
    transport.id = transport_id
    return storage.save_transport(transport)

@router.delete("/transports/{transport_id}")
def delete_transport(transport_id: str):
    success = storage.delete_transport(transport_id)
    if not success:
        raise HTTPException(status_code=404, detail="输出配置不存在")
    return {"message": "删除成功"}

@router.get("/rules", response_model=list[LogGenerationRule])
def get_all_rules():
    return storage.get_all_rules()

@router.get("/rules/{rule_id}", response_model=LogGenerationRule)
def get_rule(rule_id: str):
    rule = storage.get_rule(rule_id)
    if not rule:
        raise HTTPException(status_code=404, detail="生成规则不存在")
    return rule

@router.post("/rules", response_model=LogGenerationRule)
def create_rule(rule: LogGenerationRule):
    template = storage.get_template(rule.template_id)
    if not template:
        raise HTTPException(status_code=400, detail="模板不存在")

    transport = storage.get_transport(rule.transport_id)
    if not transport:
        raise HTTPException(status_code=400, detail="输出配置不存在")

    return storage.save_rule(rule)

@router.put("/rules/{rule_id}", response_model=LogGenerationRule)
def update_rule(rule_id: str, rule: LogGenerationRule):
    existing = storage.get_rule(rule_id)
    if not existing:
        raise HTTPException(status_code=404, detail="生成规则不存在")

    template = storage.get_template(rule.template_id)
    if not template:
        raise HTTPException(status_code=400, detail="模板不存在")

    transport = storage.get_transport(rule.transport_id)
    if not transport:
        raise HTTPException(status_code=400, detail="输出配置不存在")

    rule.id = rule_id
    return storage.save_rule(rule)

@router.delete("/rules/{rule_id}")
def delete_rule(rule_id: str):
    success = storage.delete_rule(rule_id)
    if not success:
        raise HTTPException(status_code=404, detail="生成规则不存在")
    return {"message": "删除成功"}

DB_PATH = Path(__file__).parent.parent.parent / "logtest.db"
BACKUP_DIR = Path(__file__).parent.parent.parent / "data" / "backups"

@router.get("/backup")
def download_backup():
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    if not DB_PATH.exists():
        raise HTTPException(status_code=404, detail="数据库文件不存在")
    backup_name = f"logtest_backup_{Path(DB_PATH).stat().st_mtime:.0f}.db"
    backup_path = BACKUP_DIR / backup_name
    shutil.copy2(DB_PATH, backup_path)
    storage.add_audit_log("data.backup", "database", backup_name, "下载数据库备份")
    return FileResponse(
        path=str(backup_path),
        media_type="application/octet-stream",
        filename=backup_name
    )

@router.post("/restore")
async def restore_backup(request: Request):
    form = await request.form()
    file: UploadFile = form.get("file")
    if not file:
        raise HTTPException(status_code=400, detail="请上传备份文件")
    content = await file.read()
    if not content or len(content) < 64:
        raise HTTPException(status_code=400, detail="无效的备份文件")
    try:
        sqlite3.connect(":memory:").deserialize(content)
    except Exception:
        raise HTTPException(status_code=400, detail="无效的SQLite数据库文件")
    DB_PATH.with_suffix(".db.bak")
    import time
    if DB_PATH.exists():
        shutil.copy2(DB_PATH, str(DB_PATH) + f".bak.{int(time.time())}")
    DB_PATH.write_bytes(content)
    storage.add_audit_log("data.restore", "database", file.filename, "恢复数据库备份")
    return {"message": "数据库已恢复，请重启服务以生效"}
