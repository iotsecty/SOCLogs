from typing import Any


class LogTestBaseError(Exception):
    """系统基础异常类"""

    def __init__(self, message: str, details: dict[str, Any] | None = None):
        self.message = message
        self.details = details or {}
        super().__init__(self.message)


class TemplateError(LogTestBaseError):
    """模板相关异常"""


class TemplateNotFoundError(TemplateError):
    """模板不存在"""


class TemplateValidationError(TemplateError):
    """模板验证失败"""


class TransportError(LogTestBaseError):
    """传输相关异常"""


class TransportNotFoundError(TransportError):
    """输出配置不存在"""


class TransportConnectionError(TransportError):
    """连接失败"""


class ConfigurationError(LogTestBaseError):
    """配置错误"""


class ValidationError(LogTestBaseError):
    """数据验证错误"""


class TestExecutionError(LogTestBaseError):
    """测试执行错误"""


class RateLimitError(LogTestBaseError):
    """频率限制错误"""
