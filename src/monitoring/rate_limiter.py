import time
from collections import defaultdict
from threading import Lock


class RateLimiter:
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
        self._windows: dict[str, list[float]] = defaultdict(list)
        self._blocked: dict[str, float] = {}
        self.default_max_requests = 100
        self.default_window_seconds = 10
        self.default_block_seconds = 30

    def set_limits(self, max_requests: int, window_seconds: int, block_seconds: int = 30):
        self.default_max_requests = max_requests
        self.default_window_seconds = window_seconds
        self.default_block_seconds = block_seconds

    def is_allowed(self, identifier: str) -> bool:
        now = time.time()

        with self._lock:
            if identifier in self._blocked:
                if now - self._blocked[identifier] < self.default_block_seconds:
                    return False
                del self._blocked[identifier]

            window = self._windows[identifier]
            cutoff = now - self.default_window_seconds
            self._windows[identifier] = [t for t in window if t > cutoff]

            if len(self._windows[identifier]) >= self.default_max_requests:
                self._blocked[identifier] = now
                del self._windows[identifier]
                return False

            self._windows[identifier].append(now)
            return True

    def get_status(self, identifier: str) -> dict:
        now = time.time()
        with self._lock:
            blocked_until = 0
            if identifier in self._blocked:
                remaining = self.default_block_seconds - (now - self._blocked[identifier])
                if remaining > 0:
                    blocked_until = now + remaining

            window = self._windows.get(identifier, [])
            cutoff = now - self.default_window_seconds
            active_requests = len([t for t in window if t > cutoff])

            return {
                "blocked": blocked_until > 0,
                "blocked_until": blocked_until,
                "requests_in_window": active_requests,
                "max_requests": self.default_max_requests,
                "window_seconds": self.default_window_seconds,
            }

    def cleanup(self):
        now = time.time()
        with self._lock:
            for key in list(self._blocked.keys()):
                if now - self._blocked[key] >= self.default_block_seconds:
                    del self._blocked[key]
            for key in list(self._windows.keys()):
                cutoff = now - self.default_window_seconds
                self._windows[key] = [t for t in self._windows[key] if t > cutoff]
                if not self._windows[key] and key not in self._blocked:
                    del self._windows[key]


rate_limiter = RateLimiter()
