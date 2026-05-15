import asyncio
import time
import uuid
from datetime import datetime

from fastapi import APIRouter, HTTPException

from src.monitoring.metrics import metrics_collector
from src.schemas.log import PerformanceTestRequest, TestResult
from src.storage.db_storage import storage
from src.utils.log_generator import LogGenerator
from src.utils.transport import LogTransport

router = APIRouter()

@router.post("/performance", response_model=TestResult)
async def run_performance_test(request: PerformanceTestRequest):
    if not request.template_ids:
        raise HTTPException(status_code=400, detail="请至少选择一个模板")

    templates = []
    for tid in request.template_ids:
        t = storage.get_template(tid)
        if t:
            templates.append(t)

    if not templates:
        raise HTTPException(status_code=404, detail="选中的模板不存在")

    transport_config = storage.get_transport(request.transport_id)
    if not transport_config:
        raise HTTPException(status_code=404, detail="输出配置不存在")

    generator = LogGenerator()
    transport = LogTransport(transport_config)

    start_time = datetime.now().isoformat()
    start_timestamp = time.time()

    total_logs = 0
    sent_logs = 0
    failed_logs = 0
    latencies = []

    logs_per_second = request.rate
    logs_per_interval = max(1, logs_per_second // 10)
    interval = 0.1

    end_time = start_timestamp + request.duration

    import random

    while time.time() < end_time:
        batch_start = time.time()
        # 从选中的模板中随机选择进行生成
        logs = [generator.generate_log(random.choice(templates)) for _ in range(logs_per_interval)]

        send_start = time.time()
        results = await transport.send_concurrent(logs, min(request.concurrent_clients, len(logs)))
        send_end = time.time()

        latency = send_end - send_start
        latencies.append(latency)

        total_logs += len(logs)
        sent_logs += results["success"]
        failed_logs += results["failed"]

        elapsed = time.time() - batch_start
        if elapsed < interval:
            await asyncio.sleep(interval - elapsed)

    end_time_iso = datetime.now().isoformat()
    total_duration = time.time() - start_timestamp

    throughput = sent_logs / total_duration if total_duration > 0 else 0
    avg_latency = sum(latencies) / len(latencies) if latencies else 0
    max_latency = max(latencies) if latencies else 0
    min_latency = min(latencies) if latencies else 0

    result = TestResult(
        id=str(uuid.uuid4()),
        test_name=request.test_name,
        template_ids=request.template_ids,
        transport_id=request.transport_id,
        start_time=start_time,
        end_time=end_time_iso,
        total_logs=total_logs,
        sent_logs=sent_logs,
        failed_logs=failed_logs,
        avg_latency=avg_latency,
        max_latency=max_latency,
        min_latency=min_latency,
        throughput=throughput,
        details={
            "duration": request.duration,
            "rate": request.rate,
            "concurrent_clients": request.concurrent_clients,
            "protocol": transport_config.protocol.value,
            "target_host": transport_config.host,
            "target_port": transport_config.port
        }
    )

    storage.save_test_result(result)
    metrics_collector.record_log_generated(total_logs)
    metrics_collector.record_log_sent(sent_logs)
    return result

@router.get("/results", response_model=list[TestResult])
def get_test_results():
    return storage.get_all_test_results()

@router.get("/results/{result_id}", response_model=TestResult)
def get_test_result(result_id: str):
    result = storage.get_test_result(result_id)
    if not result:
        raise HTTPException(status_code=404, detail="测试结果不存在")
    return result

@router.delete("/results/{result_id}")
def delete_test_result(result_id: str):
    result = storage.get_test_result(result_id)
    if not result:
        raise HTTPException(status_code=404, detail="测试结果不存在")

    storage.delete_test_result(result_id)
    return {"message": "删除成功"}
