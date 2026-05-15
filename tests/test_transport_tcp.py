from unittest.mock import AsyncMock, MagicMock

import pytest

from src.schemas.log import TransportConfig, TransportProtocol
from src.utils.transport import LogTransport


class TestLogTransportTCP:
    @pytest.mark.asyncio
    async def test_send_tcp_success(self):
        config = TransportConfig(
            name="Test TCP",
            protocol=TransportProtocol.TCP,
            host="127.0.0.1",
            port=514,
            timeout=10,
            buffer_size=4096
        )
        config.id = "test-tcp-id"

        transport = LogTransport(config)

        mock_writer = MagicMock()
        mock_writer.drain = AsyncMock()

        result = await transport.send_tcp("test log message", mock_writer)

        assert result is True
        mock_writer.write.assert_called_once()

    @pytest.mark.asyncio
    async def test_send_tcp_failure(self):
        config = TransportConfig(
            name="Test TCP",
            protocol=TransportProtocol.TCP,
            host="127.0.0.1",
            port=514,
            timeout=10,
            buffer_size=4096
        )
        config.id = "test-tcp-id"

        transport = LogTransport(config)

        mock_writer = MagicMock()
        mock_writer.drain = AsyncMock()
        mock_writer.drain.side_effect = Exception("Drain failed")

        result = await transport.send_tcp("test log message", mock_writer)

        assert result is False

    @pytest.mark.asyncio
    async def test_send_log_tcp_with_writer(self):
        config = TransportConfig(
            name="Test TCP",
            protocol=TransportProtocol.TCP,
            host="127.0.0.1",
            port=514,
            timeout=10,
            buffer_size=4096
        )
        config.id = "test-tcp-id"

        transport = LogTransport(config)
        mock_writer = MagicMock()
        mock_writer.drain = AsyncMock()

        result = await transport.send_log("test", mock_writer)

        assert result is True

    @pytest.mark.asyncio
    async def test_send_log_tcp_without_writer(self):
        config = TransportConfig(
            name="Test TCP",
            protocol=TransportProtocol.TCP,
            host="127.0.0.1",
            port=514,
            timeout=10,
            buffer_size=4096
        )
        config.id = "test-tcp-id"

        transport = LogTransport(config)

        result = await transport.send_log("test")

        assert result is False
