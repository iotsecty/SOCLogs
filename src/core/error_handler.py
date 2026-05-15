from fastapi import HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from src.core.exceptions import LogTestBaseError, RateLimitError
from src.core.logger import get_logger

logger = get_logger(__name__)


async def exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """全局异常处理器"""

    if isinstance(exc, HTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "error": exc.detail if isinstance(exc.detail, str) else "请求失败",
                "details": exc.detail if not isinstance(exc.detail, str) else {},
                "code": "HTTPException",
            },
        )

    if isinstance(exc, RequestValidationError):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={
                "success": False,
                "error": "请求参数校验失败",
                "details": exc.errors(),
                "code": "RequestValidationError",
            },
        )

    if isinstance(exc, RateLimitError):
        logger.warning(f"限流: {exc.message}")
        return JSONResponse(
            status_code=429,
            content={
                "success": False,
                "error": exc.message,
                "details": {},
                "code": "RateLimitError"
            }
        )

    if isinstance(exc, LogTestBaseError):
        logger.warning(f"业务异常: {exc.message}", extra={"details": exc.details})
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "success": False,
                "error": exc.message,
                "details": exc.details,
                "code": exc.__class__.__name__
            }
        )

    if isinstance(exc, SQLAlchemyError):
        logger.error(f"数据库错误: {str(exc)}", exc_info=True)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "success": False,
                "error": "数据库操作失败",
                "details": {"type": type(exc).__name__},
                "code": "DatabaseError"
            }
        )

    logger.error(f"未捕获的异常: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "success": False,
            "error": "服务器内部错误",
            "details": {},
            "code": "InternalError"
        }
    )
