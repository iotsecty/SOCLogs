from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./logtest.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def create_tables():
    from src.models.log_models import (
        LogModuleDB,
        LogSendTaskDB,
        ModuleTemplateMappingDB,
        ScheduledTaskDB,
        TemplateVersionDB,
        AuditLogDB,
    )
    Base.metadata.create_all(bind=engine)
    from sqlalchemy import inspect
    inspector = inspect(engine)
    existing_tables = inspector.get_table_names()
    if 'log_modules' not in existing_tables:
        LogModuleDB.__table__.create(engine, checkfirst=True)
    if 'module_template_mapping' not in existing_tables:
        ModuleTemplateMappingDB.__table__.create(engine, checkfirst=True)
    if 'scheduled_tasks' not in existing_tables:
        ScheduledTaskDB.__table__.create(engine, checkfirst=True)
    if 'log_send_tasks' not in existing_tables:
        LogSendTaskDB.__table__.create(engine, checkfirst=True)
    if 'template_versions' not in existing_tables:
        TemplateVersionDB.__table__.create(engine, checkfirst=True)
    if 'audit_logs' not in existing_tables:
        AuditLogDB.__table__.create(engine, checkfirst=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
