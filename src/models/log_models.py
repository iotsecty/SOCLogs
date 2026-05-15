import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from src.schemas.log import DeviceType, LogLevel, LogType, SendMode, TransportProtocol
from src.storage.database import Base


class LogModuleDB(Base):
    __tablename__ = "log_modules"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(100), nullable=False)
    code = Column(String(50), nullable=False, unique=True)
    parent_id = Column(String(36), ForeignKey("log_modules.id"), nullable=True)
    level = Column(Integer, default=1)
    description = Column(String(500))
    icon = Column(String(50))
    sort_order = Column(Integer, default=0)
    enabled = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    parent = relationship("LogModuleDB", remote_side=[id], backref="children")

class ModuleTemplateMappingDB(Base):
    __tablename__ = "module_template_mapping"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    module_id = Column(String(36), ForeignKey("log_modules.id"), nullable=False)
    template_id = Column(String(36), ForeignKey("log_templates.id"), nullable=False)
    log_category = Column(String(50), nullable=False)
    weight = Column(Integer, default=1)
    enabled = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)

    module = relationship("LogModuleDB")
    template = relationship("LogTemplateDB")

class LogTemplateDB(Base):
    __tablename__ = "log_templates"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(100), nullable=False, unique=True)
    log_type = Column(Enum(LogType), nullable=False)
    device_type = Column(Enum(DeviceType), nullable=False)
    level = Column(Enum(LogLevel), nullable=False)
    template = Column(Text, nullable=False)
    description = Column(String(500))
    fields = Column(Text)
    enabled = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

class TransportConfigDB(Base):
    __tablename__ = "transport_configs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(100), nullable=False, unique=True)
    protocol = Column(Enum(TransportProtocol), nullable=False)
    host = Column(String(50), default="127.0.0.1")
    port = Column(Integer, default=514)
    timeout = Column(Integer, default=10)
    buffer_size = Column(Integer, default=4096)
    enabled = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

class LogGenerationRuleDB(Base):
    __tablename__ = "generation_rules"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(100), nullable=False, unique=True)
    template_id = Column(String(36), ForeignKey("log_templates.id"))
    transport_id = Column(String(36), ForeignKey("transport_configs.id"))
    frequency = Column(Integer, default=1)
    count = Column(Integer, default=100)
    duration = Column(Integer)
    enabled = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    template = relationship("LogTemplateDB")
    transport = relationship("TransportConfigDB")

class SentLogDB(Base):
    __tablename__ = "sent_logs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    template_id = Column(String(36), ForeignKey("log_templates.id"))
    transport_id = Column(String(36), ForeignKey("transport_configs.id"))
    content = Column(Text, nullable=False)
    level = Column(Enum(LogLevel))
    device_type = Column(Enum(DeviceType))
    status = Column(String(20), default="pending")
    error_message = Column(String(500))
    sent_at = Column(DateTime, default=datetime.now)

    template = relationship("LogTemplateDB")
    transport = relationship("TransportConfigDB")

class TestResultDB(Base):
    __tablename__ = "test_results"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    test_name = Column(String(100), nullable=False)
    template_ids = Column(Text)
    transport_id = Column(String(36), ForeignKey("transport_configs.id"))
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime)
    total_logs = Column(Integer, default=0)
    sent_logs = Column(Integer, default=0)
    failed_logs = Column(Integer, default=0)
    avg_latency = Column(Float)
    max_latency = Column(Float)
    min_latency = Column(Float)
    throughput = Column(Float)
    details = Column(Text)

    transport = relationship("TransportConfigDB")

class ScheduledTaskDB(Base):
    __tablename__ = "scheduled_tasks"

    id = Column(String(50), primary_key=True)
    name = Column(String(100), nullable=False)
    template_id = Column(String(36), ForeignKey("log_templates.id"), nullable=False)
    transport_id = Column(String(36), ForeignKey("transport_configs.id"), nullable=False)
    interval_seconds = Column(Integer, nullable=False)
    count_per_run = Column(Integer, default=1)
    enabled = Column(Boolean, default=True)
    status = Column(String(20), default="running")
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    template = relationship("LogTemplateDB")
    transport = relationship("TransportConfigDB")

class LogSendTaskDB(Base):
    __tablename__ = "log_send_tasks"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(100), nullable=False)
    template_ids = Column(Text, nullable=False)
    transport_id = Column(String(36), ForeignKey("transport_configs.id"), nullable=False)
    send_mode = Column(Enum(SendMode), default=SendMode.ONCE)
    count = Column(Integer, default=100)
    interval_seconds = Column(Integer, default=60)
    frequency_per_second = Column(Integer, default=100)
    max_total = Column(Integer)
    start_time = Column(String(50))
    end_time = Column(String(50))
    enabled = Column(Boolean, default=True)
    status = Column(String(20), default="pending")
    created_at = Column(String(50))
    started_at = Column(String(50))
    sent_count = Column(Integer, default=0)
    failed_count = Column(Integer, default=0)

    transport = relationship("TransportConfigDB")


class TemplateVersionDB(Base):
    __tablename__ = "template_versions"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    template_id = Column(String(36), ForeignKey("log_templates.id"), nullable=False)
    version_number = Column(Integer, nullable=False)
    name = Column(String(100), nullable=False)
    log_type = Column(String(50), nullable=False)
    device_type = Column(String(50), nullable=False)
    level = Column(String(50), nullable=False)
    template = Column(Text, nullable=False)
    description = Column(String(500))
    fields = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    change_note = Column(String(500))

    source_template = relationship("LogTemplateDB")


class AuditLogDB(Base):
    __tablename__ = "audit_logs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    actor = Column(String(100), default="system")
    action = Column(String(100), nullable=False)
    resource_type = Column(String(100), nullable=False)
    resource_id = Column(String(100))
    summary = Column(String(500))
    details = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
