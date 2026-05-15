from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class LogCategory(str, Enum):
    SYSTEM_LOG = "系统日志"
    SECURITY_LOG = "安全日志"
    AUDIT_LOG = "审计日志"
    APPLICATION_LOG = "应用日志"
    NETWORK_LOG = "网络日志"
    DATABASE_LOG = "数据库日志"
    SECURITY_ALERT = "安全告警"
    TRAFFIC_LOG = "流量日志"
    ACCESS_LOG = "访问日志"
    ERROR_LOG = "错误日志"
    COMMAND_LOG = "命令日志"
    FILE_LOG = "文件操作日志"
    PROCESS_LOG = "进程日志"
    NETWORK_CONNECTION_LOG = "网络连接日志"

class ModuleLevel(str, Enum):
    LEVEL_1 = "1"
    LEVEL_2 = "2"
    LEVEL_3 = "3"

class LogModule(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str | None = None
    name: str
    code: str
    parent_id: str | None = None
    level: int = 1
    description: str | None = None
    icon: str | None = None
    sort_order: int = 0
    enabled: bool = True

class ModuleTreeNode(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    code: str
    icon: str | None = None
    level: int
    has_children: bool = False
    children: list["ModuleTreeNode"] = []

class ModuleTemplateMapping(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str | None = None
    module_id: str
    template_id: str
    log_category: str
    weight: int = 1
    enabled: bool = True

class ModuleWithTemplates(BaseModel):
    module: LogModule
    templates_by_category: dict[str, list[dict[str, Any]]]
    total_templates: int

class ModuleGenerateRequest(BaseModel):
    module_code: str | None = None
    category: str | None = None
    count: int | None = Field(default=None, ge=1, le=100000, description="总日志数，设置后覆盖 count_per_template")
    count_per_template: int = Field(default=10, ge=1, le=1000)
    random: bool = False
    random_count: int = Field(default=0, ge=0, le=1000)
    transport_id: str | None = None
    concurrent: int = Field(default=10, ge=1, le=100)

class ModuleBatchGenerateRequest(BaseModel):
    module_codes: list[str]
    categories: list[str] | None = None
    count: int | None = Field(default=None, ge=1, le=100000, description="总日志数，设置后覆盖 count_per_template")
    count_per_template: int = Field(default=10, ge=1, le=1000)
    random: bool = False
    random_count: int = Field(default=0, ge=0, le=1000)

class TemplateInModule(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    log_category: str
    weight: int
    log_type: str
    device_type: str
    level: str
    enabled: bool

ModuleTreeNode.model_rebuild()
