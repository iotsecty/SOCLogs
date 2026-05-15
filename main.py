# SOCLogs - A comprehensive log testing system
# Copyright (C) 2026 Your Name <your.email@example.com>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from pathlib import Path
from src.routes import log_routes, config_routes, test_routes, scheduler_routes, module_routes, metrics_routes, send_task_routes
from src.storage.database import create_tables
from src.core.logger import setup_logger, get_logger
from src.core.error_handler import exception_handler
from src.scheduler.scheduler import scheduler
from src.config.settings import settings
from src.storage.database import SessionLocal
from src.monitoring.metrics import metrics_collector

setup_logger()
logger = get_logger(__name__)

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("启动日志测试系统...")
    create_tables()
    scheduler.start()
    from src.routes.scheduler_routes import reload_persisted_tasks
    reload_persisted_tasks()
    from src.services.module_service import module_service
    init_result = module_service.initialize_modules()
    logger.info(f"模块初始化: {init_result}")

    import json
    from src.storage.db_storage import storage as _storage
    from src.schemas.log import LogTemplate
    templates_path = Path(__file__).parent / "src" / "data" / "templates.json"
    if templates_path.exists():
        with open(templates_path, "r", encoding="utf-8") as f:
            templates_data = json.load(f)
        if isinstance(templates_data, dict) and "templates" in templates_data:
            templates_data = templates_data["templates"]
        if isinstance(templates_data, list):
            db_count = len(_storage.get_all_templates())
            if db_count < len(templates_data):
                imported = 0
                for item in templates_data:
                    try:
                        template = LogTemplate(**item)
                        existing = _storage.get_template(template.id)
                        if existing:
                            continue
                        _storage.save_template(template)
                        imported += 1
                    except Exception as e:
                        logger.warning(f"导入模板失败: {e}")
                logger.info(f"模板初始化: 从JSON导入 {imported} 个模板 (原有 {db_count} 个)")
            else:
                logger.info(f"模板数据已存在: {db_count} 个")

    transports_path = Path(__file__).parent / "src" / "data" / "transports.json"
    if transports_path.exists():
        with open(transports_path, "r", encoding="utf-8") as f:
            transports_data = json.load(f)
        if isinstance(transports_data, dict) and "transports" in transports_data:
            transports_data = transports_data["transports"]
        if isinstance(transports_data, list):
            from src.schemas.log import TransportConfig
            db_count = len(_storage.get_all_transports())
            if db_count < len(transports_data):
                imported = 0
                existing_transports = _storage.get_all_transports()
                existing_names = {t.name for t in existing_transports}
                for item in transports_data:
                    try:
                        transport = TransportConfig(**item)
                        existing = _storage.get_transport(transport.id)
                        if existing or transport.name in existing_names:
                            continue
                        _storage.save_transport(transport)
                        existing_names.add(transport.name)
                        imported += 1
                    except Exception as e:
                        logger.warning(f"导入传输配置失败: {e}")
                logger.info(f"传输配置初始化: 从JSON导入 {imported} 个配置 (原有 {db_count} 个)")
            else:
                logger.info(f"传输配置数据已存在: {db_count} 个")

    mapping_result = module_service.auto_map_all_modules()
    logger.info(f"模块-模板映射初始化: {mapping_result}")

    if settings.auto_cleanup_enabled:
        from src.storage.db_storage import storage as _storage
        def _auto_cleanup():
            result = _storage.run_cleanup(
                log_retention=settings.log_retention_days,
                test_retention=settings.test_result_retention_days
            )
            logger.info(f"自动清理完成: {result}")

        scheduler.add_interval_task(
            task_id="system_auto_cleanup",
            name="自动清理过期日志",
            func=_auto_cleanup,
            seconds=settings.auto_cleanup_interval_hours * 3600
        )
        logger.info(f"已注册自动清理任务 (间隔: {settings.auto_cleanup_interval_hours}小时)")

    logger.info(f"系统启动完成 | 版本: {settings.app_version}")
    yield
    logger.info("关闭日志测试系统...")
    scheduler.stop()
    logger.info("系统已关闭")


app = FastAPI(
    title="日志测试系统",
    description="功能完善的日志测试系统，支持多种日志类型和传输协议",
    version="1.3.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    from src.monitoring.rate_limiter import rate_limiter
    client_ip = request.headers.get("X-Forwarded-For", request.client.host if request.client else "unknown")
    if not rate_limiter.is_allowed(client_ip):
        from src.core.exceptions import RateLimitError
        raise RateLimitError(f"请求过于频繁，请稍后再试")
    return await call_next(request)

app.add_exception_handler(Exception, exception_handler)
app.add_exception_handler(HTTPException, exception_handler)
app.add_exception_handler(RequestValidationError, exception_handler)

app.include_router(log_routes.router, prefix="/api/logs", tags=["日志管理"])
app.include_router(config_routes.router, prefix="/api/config", tags=["配置管理"])
app.include_router(test_routes.router, prefix="/api/test", tags=["性能测试"])
app.include_router(scheduler_routes.router, prefix="/api/scheduler", tags=["定时任务"])
app.include_router(send_task_routes.router, prefix="/api", tags=["发送任务"])
app.include_router(module_routes.router)
app.include_router(metrics_routes.router, prefix="/api", tags=["系统监控"])

static_path = Path(__file__).parent / "static"
static_path.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")




@app.get("/", tags=["首页"])
async def root():
    index_path = static_path / "index.html"
    if index_path.exists():
        return FileResponse(str(index_path))
    return {"message": "日志测试系统 API", "version": settings.app_version}


@app.get("/health", tags=["系统"])
async def health_check():
    """健康检查端点"""
    from src.storage.database import SessionLocal
    from sqlalchemy import text
    db_ok = False
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        db.close()
        db_ok = True
    except Exception:
        db_ok = False

    return {
        "success": db_ok,
        "status": "healthy" if db_ok else "degraded",
        "version": settings.app_version,
        "database": "connected" if db_ok else "disconnected",
        "scheduler": scheduler.is_running()
    }


@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    """认证中间件"""
    if settings.auth_enabled:
        auth_header = request.headers.get("X-API-Key", "")
        if auth_header != settings.auth_api_key:
            return JSONResponse(
                status_code=401,
                content={"success": False, "error": "未授权访问", "code": "Unauthorized"}
            )
    return await call_next(request)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """请求日志中间件"""
    import time
    start_time = time.time()
    logger.info(f"请求: {request.method} {request.url.path}")

    try:
        response = await call_next(request)
    except Exception as e:
        metrics_collector.record_error(error_type=type(e).__name__)
        logger.error(f"请求处理失败: {str(e)}", exc_info=True)
        raise

    process_time = time.time() - start_time
    metrics_collector.record_request(path=request.url.path, duration=process_time)
    logger.info(
        f"响应: {request.method} {request.url.path} - "
        f"状态码: {response.status_code} - "
        f"耗时: {process_time:.3f}s"
    )

    return response


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)
