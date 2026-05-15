from fastapi import APIRouter

from src.monitoring.metrics import metrics_collector

router = APIRouter()


@router.get("/metrics")
def get_metrics():
    return metrics_collector.get_metrics()


@router.post("/metrics/reset")
def reset_metrics():
    metrics_collector.reset()
    return {"message": "指标已重置"}


@router.get("/health/detailed")
def detailed_health():
    from src.scheduler.scheduler import scheduler
    from src.storage.database import SessionLocal

    db_ok = False
    try:
        db = SessionLocal()
        from sqlalchemy import text
        db.execute(text("SELECT 1"))
        db.close()
        db_ok = True
    except Exception:
        db_ok = False

    return {
        "status": "healthy" if db_ok else "degraded",
        "database": "connected" if db_ok else "disconnected",
        "scheduler": scheduler.is_running(),
        "version": "1.3.0"
    }
