import time
from collections import defaultdict
from threading import Lock


class MetricsCollector:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self._lock = Lock()
        self.reset()

    def reset(self):
        with self._lock:
            self.request_count = 0
            self.logs_generated = 0
            self.logs_sent = 0
            self.errors_total = 0
            self._request_times = []
            self._request_counts: dict[str, int] = defaultdict(int)
            self._error_counts: dict[str, int] = defaultdict(int)
            self._start_time = time.time()

    def record_request(self, path: str, duration: float):
        with self._lock:
            self.request_count += 1
            self._request_counts[path] += 1
            self._request_times.append(duration)

    def record_log_generated(self, count: int = 1):
        with self._lock:
            self.logs_generated += count

    def record_log_sent(self, count: int = 1):
        with self._lock:
            self.logs_sent += count

    def record_error(self, error_type: str = "unknown"):
        with self._lock:
            self.errors_total += 1
            self._error_counts[error_type] += 1

    def get_metrics(self) -> dict:
        with self._lock:
            uptime = time.time() - self._start_time
            avg_latency = 0.0
            if self._request_times:
                avg_latency = sum(self._request_times) / len(self._request_times)

            p99_latency = 0.0
            if self._request_times:
                sorted_times = sorted(self._request_times)
                idx = int(len(sorted_times) * 0.99)
                p99_latency = sorted_times[min(idx, len(sorted_times) - 1)]

            return {
                "uptime_seconds": uptime,
                "request_count": self.request_count,
                "logs_generated": self.logs_generated,
                "logs_sent": self.logs_sent,
                "errors_total": self.errors_total,
                "avg_latency_ms": round(avg_latency * 1000, 2),
                "p99_latency_ms": round(p99_latency * 1000, 2),
                "requests_per_second": round(self.request_count / uptime, 2) if uptime > 0 else 0,
                "logs_per_second": round(self.logs_sent / uptime, 2) if uptime > 0 else 0,
            }


metrics_collector = MetricsCollector()
