import uuid

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.core.logger import get_logger
from src.scheduler.scheduler import scheduler
from src.services.log_sender_service import log_sender_service
from src.storage.db_storage import storage
from src.utils.log_generator import LogGenerator
from src.utils.transport import LogTransport

router = APIRouter()
logger = get_logger(__name__)


class ScheduleTaskCreate(BaseModel):
    name: str
    template_id: str
    transport_id: str
    interval_seconds: int
    count_per_run: int = 1


class ScheduleTaskUpdate(BaseModel):
    name: str | None = None
    interval_seconds: int | None = None
    count_per_run: int | None = None
    enabled: bool | None = None


class ScheduledTaskResponse(BaseModel):
    id: str
    name: str
    template_id: str
    transport_id: str
    interval_seconds: int
    count_per_run: int
    enabled: bool
    status: str


def _reload_persisted_tasks():
    persisted = storage.get_all_scheduled_tasks()
    for task_ctx in persisted:
        if task_ctx["enabled"]:
            task_id = task_ctx["id"]
            task_func = _create_task_func(task_id, task_ctx["template_id"],
                                          task_ctx["transport_id"], task_ctx["count_per_run"])
            scheduler.add_interval_task(
                task_id=task_id,
                name=task_ctx["name"],
                func=task_func,
                seconds=task_ctx["interval_seconds"]
            )
            logger.info(f"已恢复定时任务: {task_ctx['name']} ({task_id})")


def reload_persisted_tasks():
    if scheduler.is_running():
        _reload_persisted_tasks()


async def _run_scheduled_task(task_id: str, template_id: str, transport_id: str, count: int):
    """执行定时任务"""
    try:
        template = storage.get_template(template_id)
        if not template:
            logger.error(f"任务 {task_id}: 模板不存在")
            return

        transport_config = storage.get_transport(transport_id)
        if not transport_config:
            logger.error(f"任务 {task_id}: 输出配置不存在")
            return

        generator = LogGenerator()
        transport = LogTransport(transport_config)

        logs = generator.generate_batch_logs(template, count)

        for log_entry in logs:
            await transport.send_log(log_entry["content"])
            storage.save_sent_log(
                template_id=template_id,
                transport_id=transport_id,
                content=log_entry["content"],
                level=log_entry["level"],
                device_type=log_entry["device_type"],
                status="sent"
            )
    except Exception as e:
        logger.error(f"任务执行失败: {str(e)}")


def _create_task_func(task_id: str, template_id: str, transport_id: str, count: int):
    """创建任务函数"""
    async def task_func():
        await _run_scheduled_task(task_id, template_id, transport_id, count)
    return task_func


@router.post("/tasks", response_model=dict)
def create_scheduled_task(task: ScheduleTaskCreate):
    """创建定时任务"""
    template = storage.get_template(task.template_id)
    if not template:
        raise HTTPException(status_code=400, detail="模板不存在")

    transport = storage.get_transport(task.transport_id)
    if not transport:
        raise HTTPException(status_code=400, detail="输出配置不存在")

    if task.interval_seconds < 1:
        raise HTTPException(status_code=400, detail="间隔时间必须大于0")

    task_id = f"scheduled_{uuid.uuid4().hex[:12]}"

    task_func = _create_task_func(task_id, task.template_id, task.transport_id, task.count_per_run)

    scheduler.add_interval_task(
        task_id=task_id,
        name=task.name,
        func=task_func,
        seconds=task.interval_seconds
    )

    storage.save_scheduled_task(
        task_id=task_id,
        name=task.name,
        template_id=task.template_id,
        transport_id=task.transport_id,
        interval_seconds=task.interval_seconds,
        count_per_run=task.count_per_run
    )

    return storage.get_scheduled_task(task_id)


@router.get("/tasks", response_model=list[dict])
def get_all_scheduled_tasks():
    return storage.get_all_scheduled_tasks()


@router.get("/tasks/status")
def get_scheduler_status():
    all_tasks = storage.get_all_scheduled_tasks()
    return {
        "running": scheduler.is_running(),
        "jobs": scheduler.get_running_jobs(),
        "total_tasks": len(all_tasks)
    }


@router.get("/tasks/overview")
def get_tasks_overview():
    scheduled = storage.get_all_scheduled_tasks()
    send_tasks = storage.get_all_send_tasks()
    test_results = storage.get_all_test_results()

    unified = []
    for task in scheduled:
        unified.append({
            "id": task["id"],
            "name": task["name"],
            "type": "scheduled",
            "type_label": "定时任务",
            "status": task.get("status", "unknown"),
            "sent_count": None,
            "failed_count": None,
            "progress": None,
            "last_error": None,
        })

    for task in send_tasks:
        total = task.max_total or task.count
        progress = round(min((task.sent_count + task.failed_count) / total, 1) * 100, 2) if total else None
        unified.append({
            "id": task.id,
            "name": task.name,
            "type": "send",
            "type_label": "发送任务",
            "status": task.status,
            "sent_count": task.sent_count,
            "failed_count": task.failed_count,
            "progress": progress,
            "last_error": "存在发送失败" if task.failed_count else None,
        })

    for result in test_results[:20]:
        progress = 100 if result.total_logs else None
        unified.append({
            "id": result.id,
            "name": result.test_name,
            "type": "performance",
            "type_label": "性能测试",
            "status": "completed",
            "sent_count": result.sent_logs,
            "failed_count": result.failed_logs,
            "progress": progress,
            "last_error": "存在测试失败日志" if result.failed_logs else None,
        })

    return {
        "total": len(unified),
        "running": sum(1 for item in unified if item["status"] in {"running", "sending"}),
        "failed": sum(1 for item in unified if item["failed_count"] and item["failed_count"] > 0),
        "tasks": unified,
    }


@router.post("/tasks/actions/{task_type}/{task_id}/{action}")
async def run_task_action(task_type: str, task_id: str, action: str):
    if action not in {"stop", "retry", "pause", "resume"}:
        raise HTTPException(status_code=400, detail="不支持的任务操作")

    if task_type == "scheduled":
        if action == "pause":
            return pause_scheduled_task(task_id)
        if action == "resume" or action == "retry":
            return resume_scheduled_task(task_id)
        if action == "stop":
            return pause_scheduled_task(task_id)

    if task_type == "send":
        if action == "stop":
            success = await log_sender_service.stop_task(task_id)
        elif action == "retry":
            success = await log_sender_service.start_task(task_id)
        elif action == "pause":
            success = await log_sender_service.pause_task(task_id)
        else:
            success = await log_sender_service.resume_task(task_id)
        if not success:
            raise HTTPException(status_code=400, detail="任务操作失败")
        storage.add_audit_log(f"task.{action}", "send_task", task_id, f"发送任务操作: {action}")
        return {"message": "操作成功"}

    raise HTTPException(status_code=400, detail="该任务类型暂不支持此操作")


@router.get("/tasks/{task_id}", response_model=dict)
def get_scheduled_task(task_id: str):
    task = storage.get_scheduled_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    return task


@router.delete("/tasks/{task_id}")
def delete_scheduled_task(task_id: str):
    if not storage.get_scheduled_task(task_id):
        raise HTTPException(status_code=404, detail="任务不存在")

    scheduler.remove_task(task_id)
    storage.delete_scheduled_task(task_id)
    storage.add_audit_log("task.delete", "scheduled_task", task_id, "删除定时任务")
    return {"message": "任务已删除"}


@router.post("/tasks/{task_id}/pause")
def pause_scheduled_task(task_id: str):
    if not storage.get_scheduled_task(task_id):
        raise HTTPException(status_code=404, detail="任务不存在")

    if scheduler.pause_task(task_id):
        storage.update_scheduled_task_status(task_id, "paused")
        storage.add_audit_log("task.pause", "scheduled_task", task_id, "暂停定时任务")
        return {"message": "任务已暂停"}
    raise HTTPException(status_code=500, detail="暂停任务失败")


@router.post("/tasks/{task_id}/resume")
def resume_scheduled_task(task_id: str):
    if not storage.get_scheduled_task(task_id):
        raise HTTPException(status_code=404, detail="任务不存在")

    if scheduler.resume_task(task_id):
        storage.update_scheduled_task_status(task_id, "running")
        storage.add_audit_log("task.resume", "scheduled_task", task_id, "恢复定时任务")
        return {"message": "任务已恢复"}
    raise HTTPException(status_code=500, detail="恢复任务失败")
