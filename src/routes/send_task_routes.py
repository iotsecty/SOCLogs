from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.schemas.log import (
    LogSendTask,
    SendTaskCreateRequest,
    SendTaskStats,
    SendTaskUpdateRequest,
)
from src.services.log_sender_service import log_sender_service

router = APIRouter(prefix="/send-tasks", tags=["发送任务"])


@router.post("", response_model=LogSendTask, summary="创建发送任务")
async def create_send_task(request: SendTaskCreateRequest):
    task = await log_sender_service.create_task(request)
    return task


@router.get("", response_model=list[LogSendTask], summary="获取所有发送任务")
async def get_all_send_tasks():
    return await log_sender_service.get_all_tasks()


@router.get("/{task_id}", response_model=LogSendTask, summary="获取单个发送任务")
async def get_send_task(task_id: str):
    task = await log_sender_service.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    return task


@router.put("/{task_id}", response_model=LogSendTask, summary="更新发送任务")
async def update_send_task(task_id: str, request: SendTaskUpdateRequest):
    updates = request.dict(exclude_unset=True)
    task = await log_sender_service.update_task(task_id, updates)
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    return task


@router.delete("/{task_id}", summary="删除发送任务")
async def delete_send_task(task_id: str):
    success = await log_sender_service.delete_task(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="任务不存在")
    return {"message": "删除成功"}


@router.post("/{task_id}/start", summary="启动发送任务")
async def start_send_task(task_id: str):
    success = await log_sender_service.start_task(task_id)
    if not success:
        raise HTTPException(status_code=400, detail="无法启动任务")
    return {"message": "任务已启动"}


@router.post("/{task_id}/stop", summary="停止发送任务")
async def stop_send_task(task_id: str):
    success = await log_sender_service.stop_task(task_id)
    if not success:
        raise HTTPException(status_code=400, detail="无法停止任务")
    return {"message": "任务已停止"}


@router.post("/{task_id}/pause", summary="暂停发送任务")
async def pause_send_task(task_id: str):
    success = await log_sender_service.pause_task(task_id)
    if not success:
        raise HTTPException(status_code=400, detail="无法暂停任务")
    return {"message": "任务已暂停"}


@router.post("/{task_id}/resume", summary="恢复发送任务")
async def resume_send_task(task_id: str):
    success = await log_sender_service.resume_task(task_id)
    if not success:
        raise HTTPException(status_code=400, detail="无法恢复任务")
    return {"message": "任务已恢复"}


@router.get("/{task_id}/stats", response_model=SendTaskStats, summary="获取任务统计")
async def get_task_stats(task_id: str):
    stats = await log_sender_service.get_task_stats(task_id)
    if not stats:
        raise HTTPException(status_code=404, detail="任务不存在")
    return stats


class DirectSendRequest(BaseModel):
    template_ids: list[str]
    transport_id: str
    count: int = 100
    frequency_per_second: int = 100


class RawSendRequest(BaseModel):
    logs: list[str]
    transport_id: str
    frequency_per_second: int = 100
    repeat_count: int = 1
    repeat_interval: int = 1


@router.post("/send-direct", summary="直接发送日志")
async def send_logs_direct(request: DirectSendRequest):
    try:
        result = await log_sender_service.send_logs_direct(
            template_ids=request.template_ids,
            transport_id=request.transport_id,
            count=request.count,
            frequency_per_second=request.frequency_per_second,
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/send-raw", summary="发送原始日志")
async def send_logs_raw(request: RawSendRequest):
    try:
        result = await log_sender_service.send_logs_raw(
            raw_logs=request.logs,
            transport_id=request.transport_id,
            frequency_per_second=request.frequency_per_second,
            repeat_count=request.repeat_count,
            repeat_interval=request.repeat_interval,
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


class ConnectionTestRequest(BaseModel):
    transport_id: str


@router.post("/test-connection", summary="测试传输连接")
async def test_connection(request: ConnectionTestRequest):
    try:
        result = await log_sender_service.test_connection(request.transport_id)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
