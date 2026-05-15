import asyncio
import uuid
from datetime import datetime
from typing import Any

from src.core.logger import get_logger
from src.schemas.log import (
    LogSendTask,
    SendMode,
    SendTaskCreateRequest,
    SendTaskStats,
)
from src.storage.db_storage import storage
from src.utils.log_generator import LogGenerator
from src.utils.transport import LogTransport

logger = get_logger(__name__)


class LogSenderService:
    def __init__(self):
        self._tasks: dict[str, SendTaskRunner] = {}
        self._lock = asyncio.Lock()

    async def create_task(self, request: SendTaskCreateRequest) -> LogSendTask:
        task_id = str(uuid.uuid4())
        now = datetime.now().isoformat()

        task = LogSendTask(
            id=task_id,
            name=request.name,
            template_ids=request.template_ids,
            transport_id=request.transport_id,
            send_mode=request.send_mode,
            count=request.count,
            interval_seconds=request.interval_seconds,
            frequency_per_second=request.frequency_per_second,
            max_total=request.max_total,
            start_time=request.start_time,
            end_time=request.end_time,
            enabled=True,
            status="pending",
            created_at=now,
            started_at=None,
            sent_count=0,
            failed_count=0,
        )

        storage.save_send_task(task)
        logger.info(f"创建日志发送任务: {task.name} (ID: {task_id})")
        return task

    async def get_task(self, task_id: str) -> LogSendTask | None:
        return storage.get_send_task(task_id)

    async def get_all_tasks(self) -> list[LogSendTask]:
        return storage.get_all_send_tasks()

    async def update_task(self, task_id: str, updates: dict) -> LogSendTask | None:
        task = storage.get_send_task(task_id)
        if not task:
            return None

        for key, value in updates.items():
            if hasattr(task, key) and value is not None:
                setattr(task, key, value)

        storage.save_send_task(task)
        logger.info(f"更新日志发送任务: {task_id}")
        return task

    async def delete_task(self, task_id: str) -> bool:
        await self.stop_task(task_id)
        success = storage.delete_send_task(task_id)
        if success:
            logger.info(f"删除日志发送任务: {task_id}")
        return success

    async def start_task(self, task_id: str) -> bool:
        async with self._lock:
            if task_id in self._tasks:
                logger.warning(f"任务已在运行: {task_id}")
                return False

            task = storage.get_send_task(task_id)
            if not task or not task.enabled:
                logger.warning(f"任务不存在或未启用: {task_id}")
                return False

            runner = SendTaskRunner(task, self._update_task_status)
            self._tasks[task_id] = runner

            task.status = "running"
            task.started_at = datetime.now().isoformat()
            storage.save_send_task(task)

            asyncio.create_task(runner.run())
            logger.info(f"启动日志发送任务: {task.name} (ID: {task_id})")
            return True

    async def stop_task(self, task_id: str) -> bool:
        async with self._lock:
            runner = self._tasks.get(task_id)
            if not runner:
                return False

            runner.stop()
            del self._tasks[task_id]

            task = storage.get_send_task(task_id)
            if task:
                task.status = "stopped"
                storage.save_send_task(task)

            logger.info(f"停止日志发送任务: {task_id}")
            return True

    async def pause_task(self, task_id: str) -> bool:
        async with self._lock:
            runner = self._tasks.get(task_id)
            if not runner:
                return False

            runner.pause()

            task = storage.get_send_task(task_id)
            if task:
                task.status = "paused"
                storage.save_send_task(task)

            logger.info(f"暂停日志发送任务: {task_id}")
            return True

    async def resume_task(self, task_id: str) -> bool:
        async with self._lock:
            runner = self._tasks.get(task_id)
            if not runner:
                return False

            runner.resume()

            task = storage.get_send_task(task_id)
            if task:
                task.status = "running"
                storage.save_send_task(task)

            logger.info(f"恢复日志发送任务: {task_id}")
            return True

    async def get_task_stats(self, task_id: str) -> SendTaskStats | None:
        task = storage.get_send_task(task_id)
        if not task:
            return None

        return SendTaskStats(
            task_id=task.id,
            name=task.name,
            status=task.status,
            sent_count=task.sent_count,
            failed_count=task.failed_count,
            start_time=task.started_at,
            last_send_time=None,
            avg_latency_ms=None,
        )

    async def _update_task_status(self, task_id: str, sent: int, failed: int):
        task = storage.get_send_task(task_id)
        if task:
            task.sent_count += sent
            task.failed_count += failed
            storage.save_send_task(task)

    async def send_logs_direct(
        self,
        template_ids: list[str],
        transport_id: str,
        count: int = 100,
        frequency_per_second: int = 100,
    ) -> dict[str, Any]:
        transport_config = storage.get_transport(transport_id)
        if not transport_config:
            raise ValueError("传输配置不存在")

        generator = LogGenerator()
        transport = LogTransport(transport_config)
        all_log_contents = []

        for template_id in template_ids:
            template = storage.get_template(template_id)
            if not template:
                raise ValueError(f"模板 {template_id} 不存在")

            logs = generator.generate_batch_logs(template, count)
            all_log_contents.extend([log["content"] for log in logs])

        delay = 1.0 / frequency_per_second if frequency_per_second > 0 else 0
        sent = 0
        failed = 0

        for log_content in all_log_contents:
            success = await transport.send_log(log_content)
            if success:
                sent += 1
            else:
                failed += 1

            if delay > 0:
                await asyncio.sleep(delay)

        return {
            "total": len(all_log_contents),
            "sent": sent,
            "failed": failed,
            "transport": transport_config.name,
        }

    async def send_logs_raw(
        self,
        raw_logs: list[str],
        transport_id: str,
        frequency_per_second: int = 100,
        repeat_count: int = 1,
        repeat_interval: int = 1,
    ) -> dict[str, Any]:
        transport_config = storage.get_transport(transport_id)
        if not transport_config:
            raise ValueError("传输配置不存在")

        transport = LogTransport(transport_config)
        delay = 1.0 / frequency_per_second if frequency_per_second > 0 else 0
        sent = 0
        failed = 0
        effective_logs = [log for log in raw_logs if log.strip()]
        total_logs = len(effective_logs) * repeat_count
        cancelled = False

        for round_num in range(repeat_count):
            if cancelled:
                break
            for log_content in effective_logs:
                success = await transport.send_log(log_content)
                if success:
                    sent += 1
                else:
                    failed += 1
                if delay > 0:
                    await asyncio.sleep(delay)
            if repeat_count > 1 and round_num < repeat_count - 1:
                await asyncio.sleep(repeat_interval)

        return {
            "total": total_logs,
            "sent": sent,
            "failed": failed,
            "transport": transport_config.name,
            "repeats": repeat_count,
        }

    async def test_connection(self, transport_id: str) -> dict[str, Any]:
        transport_config = storage.get_transport(transport_id)
        if not transport_config:
            raise ValueError("传输配置不存在")

        import time
        start = time.monotonic()

        try:
            transport = LogTransport(transport_config)
            test_msg = f"SOCLogs Connection Test - {datetime.now().isoformat()}"
            success = await transport.send_log(test_msg)
            elapsed = round((time.monotonic() - start) * 1000, 2)

            return {
                "success": success,
                "message": "连接成功" if success else "发送失败",
                "transport": transport_config.name,
                "protocol": transport_config.protocol.value,
                "host": transport_config.host,
                "port": transport_config.port,
                "latency_ms": elapsed,
            }
        except Exception as e:
            elapsed = round((time.monotonic() - start) * 1000, 2)
            return {
                "success": False,
                "message": str(e),
                "transport": transport_config.name,
                "protocol": transport_config.protocol.value if hasattr(transport_config.protocol, 'value') else str(transport_config.protocol),
                "host": transport_config.host,
                "port": transport_config.port,
                "latency_ms": elapsed,
            }


class SendTaskRunner:
    def __init__(
        self, task: LogSendTask, update_callback
    ):
        self._task = task
        self._update_callback = update_callback
        self._running = False
        self._paused = False
        self._stop_event = asyncio.Event()
        self._pause_event = asyncio.Event()
        self._pause_event.set()

    def stop(self):
        self._running = False
        self._stop_event.set()

    def pause(self):
        self._paused = True
        self._pause_event.clear()

    def resume(self):
        self._paused = False
        self._pause_event.set()

    async def run(self):
        self._running = True

        try:
            if self._task.send_mode == SendMode.ONCE:
                await self._run_once()
            else:
                await self._run_loop()
        finally:
            self._running = False

    async def _run_once(self):
        await self._send_batch()

    async def _run_loop(self):
        while self._running:
            if self._task.max_total is not None:
                task = storage.get_send_task(self._task.id)
                if task:
                    total_sent = task.sent_count + task.failed_count
                    if total_sent >= self._task.max_total:
                        logger.info(f"任务达到最大发送量: {self._task.id}")
                        break

            await self._send_batch()

            if self._running:
                await asyncio.wait(
                    [asyncio.create_task(self._stop_event.wait()), asyncio.create_task(asyncio.sleep(self._task.interval_seconds))],
                    return_when=asyncio.FIRST_COMPLETED,
                )

        task = storage.get_send_task(self._task.id)
        if task:
            task.status = "completed" if self._task.max_total else "stopped"
            storage.save_send_task(task)

    async def _send_batch(self):
        await self._pause_event.wait()

        if not self._running:
            return

        try:
            transport_config = storage.get_transport(self._task.transport_id)
            if not transport_config:
                logger.error(f"传输配置不存在: {self._task.transport_id}")
                return

            generator = LogGenerator()
            transport = LogTransport(transport_config)
            all_log_contents = []

            for template_id in self._task.template_ids:
                template = storage.get_template(template_id)
                if not template:
                    logger.warning(f"模板不存在: {template_id}")
                    continue

                logs = generator.generate_batch_logs(template, self._task.count)
                all_log_contents.extend([log["content"] for log in logs])

            delay = 1.0 / self._task.frequency_per_second if self._task.frequency_per_second > 0 else 0
            sent = 0
            failed = 0

            for log_content in all_log_contents:
                if not self._running:
                    break

                await self._pause_event.wait()

                success = await transport.send_log(log_content)
                if success:
                    sent += 1
                else:
                    failed += 1

                if delay > 0:
                    await asyncio.sleep(delay)

            if self._update_callback:
                await self._update_callback(self._task.id, sent, failed)

            logger.debug(f"任务 {self._task.id} 批次发送完成: 成功 {sent}, 失败 {failed}")

        except Exception as e:
            logger.error(f"任务 {self._task.id} 执行失败: {str(e)}")


log_sender_service = LogSenderService()
