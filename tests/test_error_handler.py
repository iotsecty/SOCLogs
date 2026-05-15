from unittest.mock import MagicMock

import pytest

from src.core.error_handler import exception_handler
from src.core.exceptions import (
    TemplateNotFoundError,
    ValidationError,
)


class TestErrorHandler:
    @pytest.mark.asyncio
    async def test_template_not_found_error(self):
        mock_request = MagicMock()
        exc = TemplateNotFoundError("模板不存在", {"template_id": "123"})
        response = await exception_handler(mock_request, exc)
        assert response.status_code == 400
        assert "模板不存在" in response.body.decode()

    @pytest.mark.asyncio
    async def test_validation_error(self):
        mock_request = MagicMock()
        exc = ValidationError("数据验证失败", {"field": "name"})
        response = await exception_handler(mock_request, exc)
        assert response.status_code == 400
        assert "数据验证失败" in response.body.decode()

    @pytest.mark.asyncio
    async def test_generic_error(self):
        mock_request = MagicMock()
        exc = Exception("unexpected error")
        response = await exception_handler(mock_request, exc)
        assert response.status_code == 500
        assert "服务器内部错误" in response.body.decode()
