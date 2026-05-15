import asyncio
import socket
from typing import Any

from src.core.exceptions import TransportConnectionError
from src.schemas.log import TransportConfig, TransportProtocol


class LogTransport:
    def __init__(self, config: TransportConfig):
        self.config = config
        self.socket = None

    async def connect(self):
        if self.config.protocol == TransportProtocol.TCP:
            try:
                reader, writer = await asyncio.open_connection(
                    self.config.host,
                    self.config.port
                )
                return reader, writer
            except Exception as e:
                raise TransportConnectionError(f"TCP connection failed: {str(e)}")
        return None, None

    async def send_tcp(self, log_content: str, writer: asyncio.StreamWriter) -> bool:
        try:
            data = log_content.encode('utf-8')
            if not data.endswith(b'\n'):
                data += b'\n'
            writer.write(data)
            await writer.drain()
            return True
        except Exception:
            return False

    async def send_udp(self, log_content: str) -> bool:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, self.config.buffer_size)
            data = log_content.encode('utf-8')
            if not data.endswith(b'\n'):
                data += b'\n'
            sock.sendto(data, (self.config.host, self.config.port))
            sock.close()
            return True
        except Exception:
            return False

    async def send_log(self, log_content: str, writer: asyncio.StreamWriter = None) -> bool:
        if self.config.protocol == TransportProtocol.TCP:
            if writer:
                return await self.send_tcp(log_content, writer)
            return False
        else:
            return await self.send_udp(log_content)

    async def send_batch(self, logs: list[str], concurrent: int = 1) -> dict[str, Any]:
        results = {
            "success": 0,
            "failed": 0,
            "total": len(logs)
        }

        if self.config.protocol == TransportProtocol.TCP:
            reader, writer = await self.connect()
            try:
                for log in logs:
                    success = await self.send_tcp(log, writer)
                    if success:
                        results["success"] += 1
                    else:
                        results["failed"] += 1
            finally:
                if writer:
                    writer.close()
                    await writer.wait_closed()
        else:
            for log in logs:
                success = await self.send_udp(log)
                if success:
                    results["success"] += 1
                else:
                    results["failed"] += 1

        return results

    async def send_concurrent(self, logs: list[str], concurrent: int = 10) -> dict[str, Any]:
        results = {
            "success": 0,
            "failed": 0,
            "total": len(logs)
        }

        if self.config.protocol == TransportProtocol.TCP:
            async def send_task(logs_slice, writer):
                local_success = 0
                local_failed = 0
                for log in logs_slice:
                    success = await self.send_tcp(log, writer)
                    if success:
                        local_success += 1
                    else:
                        local_failed += 1
                return local_success, local_failed

            slice_size = (len(logs) + concurrent - 1) // concurrent
            slices = [logs[i*slice_size:(i+1)*slice_size] for i in range(concurrent)]

            tasks = []
            for _ in range(concurrent):
                reader, writer = await self.connect()
                tasks.append((writer, asyncio.create_task(send_task(slices.pop(0), writer))))

            for writer, task in tasks:
                success, failed = await task
                results["success"] += success
                results["failed"] += failed
                writer.close()
                await writer.wait_closed()
        else:
            async def send_task(log):
                return await self.send_udp(log)

            tasks = [send_task(log) for log in logs]
            results_list = await asyncio.gather(*tasks)

            for success in results_list:
                if success:
                    results["success"] += 1
                else:
                    results["failed"] += 1

        return results
