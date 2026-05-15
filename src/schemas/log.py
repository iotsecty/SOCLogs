from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class LogType(str, Enum):
    SYSLOG = "syslog"
    RFC5424 = "rfc5424"
    WINDOWS_EVENT = "windows_event"
    JSON = "json"
    CEF = "cef"
    LEEF = "leef"
    KVP = "kvp"
    GELF = "gelf"
    APACHE_CLF = "apache_clf"

class LogLevel(str, Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"

class DeviceType(str, Enum):
    FIREWALL = "firewall"
    IDS = "ids"
    SERVER = "server"
    SWITCH = "switch"
    ROUTER = "router"
    APPLICATION = "application"
    DATABASE = "database"
    OS = "os"

class TransportProtocol(str, Enum):
    TCP = "tcp"
    UDP = "udp"

class LogTemplate(BaseModel):
    id: str | None = None
    name: str
    log_type: LogType
    device_type: DeviceType
    level: LogLevel
    template: str
    description: str | None = None
    fields: dict[str, Any] = {}
    enabled: bool = True

class TransportConfig(BaseModel):
    id: str | None = None
    name: str
    protocol: TransportProtocol
    host: str = Field(default="127.0.0.1")
    port: int = Field(default=514, ge=1, le=65535)
    timeout: int = Field(default=10, ge=1, le=60)
    buffer_size: int = Field(default=4096, ge=512, le=65536)
    enabled: bool = True

class LogGenerationRule(BaseModel):
    id: str | None = None
    name: str
    template_id: str
    transport_id: str
    frequency: int = Field(default=1, ge=1, le=3600)
    count: int = Field(default=100, ge=1, le=100000)
    duration: int | None = None
    enabled: bool = True

class GeneratedLog(BaseModel):
    id: str
    template_id: str
    content: str
    timestamp: str
    level: LogLevel
    device_type: DeviceType
    status: str = "pending"

class TestResult(BaseModel):
    id: str
    test_name: str
    template_ids: list[str] = []
    transport_id: str = ""
    start_time: str
    end_time: str
    total_logs: int
    sent_logs: int
    failed_logs: int
    avg_latency: float
    max_latency: float
    min_latency: float
    throughput: float
    details: dict[str, Any] = {}

class GenerationRequest(BaseModel):
    template_ids: list[str]
    transport_id: str
    count: int = Field(default=100, ge=1, le=100000)
    concurrent: int = Field(default=1, ge=1, le=100)

class PerformanceTestRequest(BaseModel):
    test_name: str
    template_ids: list[str]
    transport_id: str
    duration: int = Field(default=60, ge=10, le=3600)
    rate: int = Field(default=1000, ge=1, le=100000)
    concurrent_clients: int = Field(default=10, ge=1, le=100)


class SendMode(str, Enum):
    ONCE = "once"
    LOOP = "loop"


class LogSendTask(BaseModel):
    id: str | None = None
    name: str
    template_ids: list[str]
    transport_id: str
    send_mode: SendMode = Field(default=SendMode.ONCE)
    count: int = Field(default=100, ge=1, le=100000)
    interval_seconds: int = Field(default=60, ge=1, le=86400)
    frequency_per_second: int = Field(default=100, ge=1, le=10000)
    max_total: int | None = None
    start_time: str | None = None
    end_time: str | None = None
    enabled: bool = True
    status: str = "pending"
    created_at: str | None = None
    started_at: str | None = None
    sent_count: int = 0
    failed_count: int = 0


class SendTaskCreateRequest(BaseModel):
    name: str
    template_ids: list[str]
    transport_id: str
    send_mode: SendMode = SendMode.ONCE
    count: int = Field(default=100, ge=1, le=100000)
    interval_seconds: int = Field(default=60, ge=1, le=86400)
    frequency_per_second: int = Field(default=100, ge=1, le=10000)
    max_total: int | None = None
    start_time: str | None = None
    end_time: str | None = None


class SendTaskUpdateRequest(BaseModel):
    name: str | None = None
    template_ids: list[str] | None = None
    transport_id: str | None = None
    send_mode: SendMode | None = None
    count: int | None = Field(default=None, ge=1, le=100000)
    interval_seconds: int | None = Field(default=None, ge=1, le=86400)
    frequency_per_second: int | None = Field(default=None, ge=1, le=10000)
    max_total: int | None = None
    enabled: bool | None = None


class SendTaskStats(BaseModel):
    task_id: str
    name: str
    status: str
    sent_count: int
    failed_count: int
    start_time: str | None
    last_send_time: str | None
    avg_latency_ms: float | None
