import os

from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env")

    app_name: str = "日志测试系统"
    app_version: str = "1.3.0"
    default_host: str = "127.0.0.1"
    default_port: int = 514
    default_protocol: str = "udp"
    max_concurrent_clients: int = 100
    max_log_rate: int = 100000
    log_storage_path: str = "./data/logs"
    template_storage_path: str = "./data/templates"
    log_retention_days: int = 30
    test_result_retention_days: int = 90
    auto_cleanup_enabled: bool = True
    auto_cleanup_interval_hours: int = 24

    cors_origins: list[str] = ["*"]
    auth_enabled: bool = False
    auth_api_key: str = ""

settings = Settings()

if not os.path.exists(settings.log_storage_path):
    os.makedirs(settings.log_storage_path)

if not os.path.exists(settings.template_storage_path):
    os.makedirs(settings.template_storage_path)
