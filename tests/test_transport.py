from unittest.mock import MagicMock, patch

import pytest

from src.schemas.log import TransportConfig, TransportProtocol
from src.utils.transport import LogTransport


class TestLogTransport:
    @pytest.mark.asyncio
    async def test_send_udp_success(self):
        config = TransportConfig(
            name="Test UDP",
            protocol=TransportProtocol.UDP,
            host="127.0.0.1",
            port=514,
            timeout=10,
            buffer_size=4096
        )
        config.id = "test-transport-id"

        transport = LogTransport(config)

        with patch('socket.socket') as mock_socket:
            mock_instance = MagicMock()
            mock_socket.return_value = mock_instance

            result = await transport.send_udp("test log message")

            assert result is True
            mock_instance.sendto.assert_called_once()

    @pytest.mark.asyncio
    async def test_send_udp_failure(self):
        config = TransportConfig(
            name="Test UDP",
            protocol=TransportProtocol.UDP,
            host="127.0.0.1",
            port=514,
            timeout=10,
            buffer_size=4096
        )
        config.id = "test-transport-id"

        transport = LogTransport(config)

        with patch('socket.socket') as mock_socket:
            mock_socket.side_effect = Exception("Connection failed")

            result = await transport.send_udp("test log message")

            assert result is False

    @pytest.mark.asyncio
    async def test_send_batch_udp(self):
        config = TransportConfig(
            name="Test UDP",
            protocol=TransportProtocol.UDP,
            host="127.0.0.1",
            port=514,
            timeout=10,
            buffer_size=4096
        )
        config.id = "test-transport-id"

        transport = LogTransport(config)

        with patch('socket.socket') as mock_socket:
            mock_instance = MagicMock()
            mock_socket.return_value = mock_instance

            logs = ["log1", "log2", "log3"]
            result = await transport.send_batch(logs)

            assert result["total"] == 3
            assert result["success"] == 3
            assert result["failed"] == 0
