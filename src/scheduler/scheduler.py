import uuid
from collections.abc import Callable
from datetime import datetime
from typing import Any

from apscheduler.jobstores.memory import MemoryJobStore
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger

from src.core.logger import get_logger

logger = get_logger(__name__)


class TaskScheduler:
    """定时任务调度器"""

    _instance = None
    _scheduler: AsyncIOScheduler | None = None
    _tasks: dict[str, dict[str, Any]] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def start(self):
        """启动调度器"""
        if self._scheduler is None:
            self._scheduler = AsyncIOScheduler(
                jobstores={"default": MemoryJobStore()},
                job_defaults={
                    "coalesce": False,
                    "max_instances": 3,
                    "misfire_grace_time": 60
                }
            )
            self._scheduler.start()
            logger.info("任务调度器已启动")

    def stop(self):
        """停止调度器"""
        if self._scheduler:
            self._scheduler.shutdown(wait=False)
            self._scheduler = None
            self._tasks = {}
            logger.info("任务调度器已停止")

    def add_interval_task(
        self,
        task_id: str,
        name: str,
        func: Callable,
        seconds: int,
        args: tuple = None,
        kwargs: dict = None
    ) -> str:
        """添加定时任务"""
        if not task_id:
            task_id = str(uuid.uuid4())

        if self._scheduler and not self._scheduler.get_job(task_id):
            self._scheduler.add_job(
                func=func,
                trigger=IntervalTrigger(seconds=seconds),
                id=task_id,
                name=name,
                args=args or (),
                kwargs=kwargs or {},
                replace_existing=True
            )
            self._tasks[task_id] = {
                "id": task_id,
                "name": name,
                "type": "interval",
                "interval_seconds": seconds,
                "func": func.__name__,
                "added_at": datetime.now().isoformat(),
                "status": "running"
            }
            logger.info(f"添加定时任务: {name} (ID: {task_id}, 间隔: {seconds}秒)")
        return task_id

    def remove_task(self, task_id: str) -> bool:
        """移除任务"""
        if self._scheduler:
            job = self._scheduler.get_job(task_id)
            if job:
                self._scheduler.remove_job(task_id)
                if task_id in self._tasks:
                    self._tasks[task_id]["status"] = "stopped"
                    self._tasks[task_id]["stopped_at"] = datetime.now().isoformat()
                logger.info(f"移除定时任务: {task_id}")
                return True
        return False

    def pause_task(self, task_id: str) -> bool:
        """暂停任务"""
        if self._scheduler:
            try:
                self._scheduler.pause_job(task_id)
                if task_id in self._tasks:
                    self._tasks[task_id]["status"] = "paused"
                logger.info(f"暂停定时任务: {task_id}")
                return True
            except Exception:
                return False
        return False

    def resume_task(self, task_id: str) -> bool:
        """恢复任务"""
        if self._scheduler:
            try:
                self._scheduler.resume_job(task_id)
                if task_id in self._tasks:
                    self._tasks[task_id]["status"] = "running"
                logger.info(f"恢复定时任务: {task_id}")
                return True
            except Exception:
                return False
        return False

    def get_task(self, task_id: str) -> dict[str, Any] | None:
        """获取任务信息"""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> dict[str, dict[str, Any]]:
        """获取所有任务"""
        return self._tasks.copy()

    def get_running_jobs(self) -> list:
        """获取运行中的任务"""
        if self._scheduler:
            jobs = self._scheduler.get_jobs()
            return [{"id": job.id, "name": job.name, "next_run": str(job.next_run_time)} for job in jobs]
        return []

    def is_running(self) -> bool:
        """检查调度器是否运行"""
        return self._scheduler is not None and self._scheduler.running


scheduler = TaskScheduler()
