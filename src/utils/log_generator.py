import random
import string
import time
import uuid
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone

from src.schemas.log import LogTemplate, LogType


class TimestampContext:
    _instance = None

    def __init__(self):
        self._base_time = None
        self._timezone = None
        self._use_utc = True
        self._burst_mode = False
        self._burst_start = None
        self._burst_count = 0

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def set_base_time(self, timestamp=None, use_utc=True):
        self._base_time = timestamp or datetime.now(timezone.utc)
        self._use_utc = use_utc
        self._timezone = timezone.utc if use_utc else None

    def get_current_time(self) -> datetime:
        if self._base_time:
            base = self._base_time
            if self._burst_mode and self._burst_start:
                elapsed = (datetime.now(timezone.utc) - self._burst_start).total_seconds()
                if elapsed < 1.0:
                    jitter_ms = random.randint(0, 50)
                    return base + timedelta(milliseconds=jitter_ms)
            return base
        return datetime.now(timezone.utc) if self._use_utc else datetime.now()

    def enable_burst_mode(self, count: int = 10):
        self._burst_mode = True
        self._burst_start = datetime.now(timezone.utc)
        self._burst_count = count

    def disable_burst_mode(self):
        self._burst_mode = False
        self._burst_start = None

    def get_syslog_format(self) -> str:
        return self.get_current_time().strftime("%b %d %H:%M:%S")

    def get_iso_format(self) -> str:
        return self.get_current_time().isoformat()

    def get_mysql_format(self) -> str:
        return self.get_current_time().strftime("%Y-%m-%d %H:%M:%S")

    def get_unix_timestamp(self) -> str:
        return str(int(self.get_current_time().timestamp()))

    def get_windows_format(self) -> str:
        return self.get_current_time().strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"

    def get_iso_milliseconds(self) -> str:
        return self.get_current_time().strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"

    def get_rfc3339(self) -> str:
        return self.get_current_time().strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"

    def get_day_of_week(self) -> int:
        return self.get_current_time().weekday()

    def get_hour_of_day(self) -> int:
        return self.get_current_time().hour

    def is_business_hours(self) -> bool:
        hour = self.get_hour_of_day()
        dow = self.get_day_of_week()
        if dow >= 5:
            return False
        return 9 <= hour <= 18

    def is_weekend(self) -> bool:
        return self.get_day_of_week() >= 5


_timestamp_context = TimestampContext()


def set_timestamp_context(timestamp=None, use_utc=True):
    _timestamp_context.set_base_time(timestamp, use_utc)


def get_timestamp_context() -> TimestampContext:
    return _timestamp_context


@contextmanager
def timestamp_context(timestamp=None, use_utc=True):
    old_base_time = _timestamp_context._base_time
    old_use_utc = _timestamp_context._use_utc
    old_burst = _timestamp_context._burst_mode
    try:
        _timestamp_context.set_base_time(timestamp, use_utc)
        yield _timestamp_context
    finally:
        _timestamp_context._base_time = old_base_time
        _timestamp_context._use_utc = old_use_utc
        _timestamp_context._burst_mode = old_burst


class IPAddressPool:
    INTERNAL_PRIVATE = [
        "10.0.0.0/8",
        "172.16.0.0/12",
        "192.168.0.0/16",
    ]

    CLOUD_PROVIDER_CN = {
        "aliyun": ["1.12.0.0/14", "14.102.0.0/21", "42.120.0.0/15"],
        "tencent": ["103.7.0.0/16", "129.211.0.0/16", "182.254.0.0/16"],
        "baidu": ["180.76.0.0/16", "119.63.192.0/21"],
        "huawei": ["119.78.0.0/15", "202.75.0.0/19"],
    }

    CLOUD_PROVIDER_GLOBAL = {
        "aws": ["8.0.0.0/8", "52.0.0.0/8", "54.0.0.0/8", "34.0.0.0/8"],
        "gcp": ["34.0.0.0/9", "35.0.0.0/9", "104.0.0.0/14"],
        "azure": ["13.0.0.0/8", "20.0.0.0/8", "40.0.0.0/8"],
    }

    TEST_NET = [
        "192.0.2.0/24",
        "198.51.100.0/24",
        "203.0.113.0/24",
    ]

    CARRIER_GRADE_NAT = [
        "100.64.0.0/10",
    ]

    INTERNET_RANGES = [
        "203.0.113.0/24",
        "198.51.100.0/24",
        "192.0.2.0/24",
        "1.1.1.0/24",
        "8.8.8.0/24",
        "9.9.9.0/24",
        "14.0.0.0/8",
        "27.0.0.0/8",
        "58.0.0.0/8",
        "60.0.0.0/8",
        "112.0.0.0/8",
        "114.0.0.0/8",
        "120.0.0.0/8",
        "121.0.0.0/8",
        "122.0.0.0/8",
        "123.0.0.0/8",
        "180.0.0.0/8",
        "183.0.0.0/8",
        "218.0.0.0/8",
        "220.0.0.0/8",
        "221.0.0.0/8",
        "222.0.0.0/8",
        "223.0.0.0/8",
    ]

    def __init__(self):
        self._internal_ips = [
            "10.10.10.0/24", "10.20.30.0/24", "10.100.0.0/24",
            "172.16.100.0/24", "172.16.200.0/24", "172.17.0.0/24",
            "192.168.1.0/24", "192.168.10.0/24", "192.168.100.0/24",
        ]
        self._realistic_internal_ranges = []
        for pool in self._internal_ips:
            base_ip = pool.split("/")[0]
            parts = base_ip.split(".")
            for i in range(1, 100):
                self._realistic_internal_ranges.append(f"{parts[0]}.{parts[1]}.{parts[2]}.{i}")

        self._cloud_cn_ips = []
        for provider, ranges in self.CLOUD_PROVIDER_CN.items():
            for pool in ranges:
                base_ip = pool.split("/")[0]
                parts = base_ip.split(".")
                for i in range(1, 100):
                    self._cloud_cn_ips.append(f"{parts[0]}.{parts[1]}.{parts[2]}.{i}")

        self._cloud_global_ips = []
        for provider, ranges in self.CLOUD_PROVIDER_GLOBAL.items():
            for pool in ranges:
                base_ip = pool.split("/")[0]
                parts = base_ip.split(".")
                for i in range(1, 100):
                    self._cloud_global_ips.append(f"{parts[0]}.{parts[1]}.{parts[2]}.{i}")

        self._internet_ips = []
        for pool in self.INTERNET_RANGES:
            base_ip = pool.split("/")[0]
            parts = base_ip.split(".")
            for i in range(1, 255):
                self._internet_ips.append(f"{parts[0]}.{parts[1]}.{parts[2]}.{i}")

        self._honeypot_ips = [
            "192.0.2.100", "192.0.2.101", "192.0.2.200",
            "198.51.100.100", "198.51.100.101", "198.51.100.200",
            "203.0.113.100", "203.0.113.101", "203.0.113.200",
        ]

        self._external_ips = self._cloud_cn_ips + self._cloud_global_ips + self._internet_ips

    def get_internal_ip(self) -> str:
        return random.choice(self._realistic_internal_ranges)

    def get_external_ip(self) -> str:
        return random.choice(self._external_ips)

    def get_attacker_ip(self) -> str:
        return random.choice(self._honeypot_ips)

    def get_cloud_cn_ip(self) -> str:
        return random.choice(self._cloud_cn_ips)

    def get_cloud_global_ip(self) -> str:
        return random.choice(self._cloud_global_ips)

    def get_partner_ip(self) -> str:
        return random.choice(self._cloud_cn_ips)


class LogCorrelationContext:
    def __init__(self):
        self.trace_id = str(uuid.uuid4())
        self.session_id = str(uuid.uuid4())
        self.transaction_id = str(uuid.uuid4())
        self.correlation_id = str(uuid.uuid4())
        self.parent_span_id = None
        self._span_counter = 0

    def next_span_id(self) -> str:
        self._span_counter += 1
        return f"{self.trace_id[:16]}-{self._span_counter:04d}"

    def generate_correlation_headers(self) -> dict[str, str]:
        return {
            "X-Trace-ID": self.trace_id,
            "X-Session-ID": self.session_id,
            "X-Correlation-ID": self.correlation_id,
        }


class RealisticDistribution:
    HTTP_STATUS_DISTRIBUTION = {
        200: 0.65,
        201: 0.08,
        204: 0.05,
        301: 0.03,
        302: 0.03,
        400: 0.04,
        401: 0.03,
        403: 0.02,
        404: 0.04,
        500: 0.015,
        502: 0.01,
        503: 0.01,
        504: 0.005,
    }

    LOG_LEVEL_DISTRIBUTION = {
        "DEBUG": 0.10,
        "INFO": 0.55,
        "WARNING": 0.20,
        "ERROR": 0.10,
        "CRITICAL": 0.05,
    }

    ERROR_TYPE_DISTRIBUTION = {
        "connection_error": 0.25,
        "authentication_error": 0.20,
        "permission_error": 0.15,
        "timeout_error": 0.15,
        "validation_error": 0.12,
        "resource_error": 0.08,
        "system_error": 0.05,
    }

    FILE_OPERATION_DISTRIBUTION = {
        "read": 0.50,
        "write": 0.20,
        "delete": 0.10,
        "execute": 0.12,
        "modify_permission": 0.08,
    }

    BUSINESS_HOUR_LOAD_FACTOR = {
        "midnight": 0.05,
        "early_morning": 0.1,
        "morning_peak": 0.85,
        "late_morning": 0.7,
        "lunch": 0.45,
        "afternoon_peak": 0.9,
        "late_afternoon": 0.6,
        "evening": 0.35,
        "night": 0.15,
        "weekend_morning": 0.25,
        "weekend_afternoon": 0.35,
        "weekend_evening": 0.2,
        "holiday": 0.2,
        "special_event": 1.5,
    }

    CHINA_HOLIDAYS = [
        (1, 1),   # New Year's Day
        (1, 2),
        (1, 3),
        (4, 4),   # Qingming Festival
        (4, 5),
        (5, 1),   # Labor Day
        (5, 2),
        (5, 3),
        (6, 2),   # Dragon Boat Festival
        (6, 3),
        (9, 15),  # Mid-Autumn Festival
        (10, 1),  # National Day
        (10, 2),
        (10, 3),
        (10, 4),
        (10, 5),
        (10, 6),
        (10, 7),
    ]

    SPECIAL_EVENTS = [
        (11, 11),  # Singles' Day
        (12, 12),  # Double 12
        (6, 18),   # JD 618
        (11, 1),   # Pre-sale start
        (11, 10),  # Pre-sale end
    ]

    @classmethod
    def get_http_status(cls) -> int:
        r = random.random()
        cumulative = 0
        for status, prob in cls.HTTP_STATUS_DISTRIBUTION.items():
            cumulative += prob
            if r <= cumulative:
                return status
        return 200

    @classmethod
    def get_log_level(cls) -> str:
        r = random.random()
        cumulative = 0
        for level, prob in cls.LOG_LEVEL_DISTRIBUTION.items():
            cumulative += prob
            if r <= cumulative:
                return level
        return "INFO"

    @classmethod
    def get_error_type(cls) -> str:
        r = random.random()
        cumulative = 0
        for error_type, prob in cls.ERROR_TYPE_DISTRIBUTION.items():
            cumulative += prob
            if r <= cumulative:
                return error_type
        return "connection_error"

    @classmethod
    def get_file_operation(cls) -> str:
        r = random.random()
        cumulative = 0
        for op, prob in cls.FILE_OPERATION_DISTRIBUTION.items():
            cumulative += prob
            if r <= cumulative:
                return op
        return "read"

    @classmethod
    def get_load_factor(cls, hour: int, day_of_week: int, month: int = None, day: int = None) -> float:
        if month is not None and day is not None:
            if (month, day) in cls.SPECIAL_EVENTS:
                return cls.BUSINESS_HOUR_LOAD_FACTOR["special_event"]
            if (month, day) in cls.CHINA_HOLIDAYS:
                return cls.BUSINESS_HOUR_LOAD_FACTOR["holiday"]

        if day_of_week >= 5:
            if 6 <= hour < 12:
                return cls.BUSINESS_HOUR_LOAD_FACTOR["weekend_morning"]
            elif 12 <= hour < 18:
                return cls.BUSINESS_HOUR_LOAD_FACTOR["weekend_afternoon"]
            elif 18 <= hour < 23:
                return cls.BUSINESS_HOUR_LOAD_FACTOR["weekend_evening"]
            else:
                return cls.BUSINESS_HOUR_LOAD_FACTOR["midnight"]

        if 0 <= hour < 3:
            return cls.BUSINESS_HOUR_LOAD_FACTOR["midnight"]
        elif 3 <= hour < 6:
            return cls.BUSINESS_HOUR_LOAD_FACTOR["early_morning"]
        elif 6 <= hour < 9:
            return cls.BUSINESS_HOUR_LOAD_FACTOR["morning_peak"]
        elif 9 <= hour < 12:
            return cls.BUSINESS_HOUR_LOAD_FACTOR["late_morning"]
        elif 12 <= hour < 14:
            return cls.BUSINESS_HOUR_LOAD_FACTOR["lunch"]
        elif 14 <= hour < 17:
            return cls.BUSINESS_HOUR_LOAD_FACTOR["afternoon_peak"]
        elif 17 <= hour < 19:
            return cls.BUSINESS_HOUR_LOAD_FACTOR["late_afternoon"]
        elif 19 <= hour < 22:
            return cls.BUSINESS_HOUR_LOAD_FACTOR["evening"]
        else:
            return cls.BUSINESS_HOUR_LOAD_FACTOR["night"]

    @classmethod
    def is_holiday(cls, month: int, day: int) -> bool:
        return (month, day) in cls.CHINA_HOLIDAYS

    @classmethod
    def is_special_event(cls, month: int, day: int) -> bool:
        return (month, day) in cls.SPECIAL_EVENTS

    @classmethod
    def should_generate_error(cls) -> bool:
        return random.random() < 0.15

    @classmethod
    def should_generate_security_event(cls) -> bool:
        return random.random() < 0.08

    @classmethod
    def should_generate_warning(cls) -> bool:
        return random.random() < 0.20


class ErrorMessageGenerator:
    ERROR_MESSAGES = {
        "connection_error": [
            "Connection refused by {target}",
            "No route to host {target}",
            "Connection timed out after {timeout}s",
            "Network unreachable",
            "Host is down",
            "Connection reset by peer",
            "Software caused connection abort",
            "Network socket is not connected",
        ],
        "authentication_error": [
            "Authentication failed for user {user}",
            "Invalid credentials for account {user}",
            "LDAP bind failed: Invalid credentials",
            "Kerberos ticket validation failed",
            "Token has expired",
            "Session authentication error",
            "Two-factor authentication failed",
        ],
        "permission_error": [
            "Permission denied: {user} lacks {permission}",
            "Access denied to resource {resource}",
            "Insufficient privileges to perform operation",
            "User {user} not authorized for action on {resource}",
            "Role-based access control: Access denied",
            "ACL permission check failed",
        ],
        "timeout_error": [
            "Operation timed out after {timeout} seconds",
            "Request timeout: no response from {target}",
            "Connection attempt timed out",
            "Read operation timed out",
            "Write operation timed out after {timeout}s",
        ],
        "validation_error": [
            "Invalid input: {field} validation failed",
            "Malformed request data",
            "Required field {field} is missing",
            "Invalid format for {field}: expected {expected}",
            "Data validation error in request payload",
        ],
        "resource_error": [
            "Insufficient disk space on {target}",
            "Out of memory error",
            "CPU usage exceeded threshold",
            "Too many open files",
            "Database connection pool exhausted",
            "Maximum request size exceeded",
        ],
        "system_error": [
            "Internal server error",
            "Service temporarily unavailable",
            "Application crashed unexpectedly",
            "Fatal error in module {module}",
            "Stack overflow in {function}",
        ],
    }

    @classmethod
    def generate(cls, error_type: str = None, **kwargs) -> str:
        if error_type is None:
            error_type = RealisticDistribution.get_error_type()

        messages = cls.ERROR_MESSAGES.get(error_type, cls.ERROR_MESSAGES["connection_error"])
        message = random.choice(messages)

        for key, value in kwargs.items():
            message = message.replace(f"{{{key}}}", str(value))

        if kwargs:
            for key in message.split():
                if key.startswith("{") and key.endswith("}"):
                    inner = key[1:-1]
                    if inner not in kwargs:
                        replacements = {
                            "timeout": random.randint(10, 120),
                            "target": "192.168.1.100",
                            "user": "admin",
                            "permission": "write",
                            "resource": "/var/data",
                            "field": "username",
                            "expected": "string",
                            "module": "core",
                            "function": "process_request",
                        }
                        message = message.replace(key, str(replacements.get(inner, "unknown")))

        return message


class AttackScenarioGenerator:
    PORT_SCAN = "port_scan"
    BRUTEFORCE = "bruteforce"
    EXPLOIT = "exploit"
    BACKDOOR = "backdoor"
    DATA_EXFILTRATION = "data_exfiltration"
    LATERAL_MOVEMENT = "lateral_movement"
    PRIVILEGE_ESCALATION = "privilege_escalation"

    SCENARIO_TEMPLATES = {
        PORT_SCAN: {
            "duration_range": (5, 30),
            "events_range": (10, 100),
            "target_ports": [21, 22, 23, 25, 80, 443, 445, 3306, 5432, 6379, 8080, 8443],
            "severity": "INFO",
        },
        BRUTEFORCE: {
            "duration_range": (60, 600),
            "events_range": (50, 500),
            "target_service": "SSH",
            "severity": "WARNING",
        },
        EXPLOIT: {
            "duration_range": (10, 60),
            "events_range": (5, 30),
            "exploit_types": ["SQL injection", "XSS", "Buffer overflow", "Remote code execution"],
            "severity": "CRITICAL",
        },
        BACKDOOR: {
            "duration_range": (30, 120),
            "events_range": (10, 50),
            "backdoor_types": ["Webshell", "Reverse shell", "Rootkit", "Cron job"],
            "severity": "CRITICAL",
        },
        DATA_EXFILTRATION: {
            "duration_range": (120, 600),
            "events_range": (20, 100),
            "data_types": ["Database dump", "File archive", "SSH tunnel", "DNS tunneling"],
            "severity": "WARNING",
        },
        LATERAL_MOVEMENT: {
            "duration_range": (60, 300),
            "events_range": (15, 60),
            "techniques": ["Pass the hash", "Remote desktop", "SMB relay", "WMI exec"],
            "severity": "CRITICAL",
        },
        PRIVILEGE_ESCALATION: {
            "duration_range": (30, 180),
            "events_range": (10, 40),
            "techniques": ["Sudo exploit", "Kernel exploit", "SUID binary", "Docker escape"],
            "severity": "CRITICAL",
        },
    }


class LogGenerator:
    def __init__(self):
        self.ip_pool = IPAddressPool()
        self.correlation_context: LogCorrelationContext | None = None

        self.user_pool = [
            "admin", "administrator", "root", "user", "guest", "testuser",
            "john.doe", "jane.smith", "backup_service", "monitoring",
            "deploy_bot", "jenkins", "gitlab_runner", "db_admin", "web_service",
            "ubuntu", "centos", "ec2-user", "azureuser", "gcplogs",
            "support", "developer", "qa_user", "prod_user", "api_user",
            "svc_account", "service_account", "automation", "bot", "cron"
        ]
        self.app_pool = [
            "nginx", "apache2", "httpd", "mysql", "postgresql", "redis",
            "memcached", "mongodb", "elasticsearch", "rabbitmq", "docker",
            "kubernetes", "jenkins", "gitlab", "jira", "confluence",
            "postfix", "sendmail", "dovecot", "bind", "isc-dhcp"
        ]
        self.action_pool = [
            "login", "logout", "create", "delete", "update", "access", "deny",
            "block", "allow", "connect", "disconnect", "query", "insert",
            "execute", "grant", "revoke", "start", "stop", "restart", "timeout",
            "accept", "reject", "drop", "reset", "failed", "succeeded"
        ]
        self.status_pool = [
            "success", "failure", "timeout", "error", "denied", "accepted",
            "completed", "pending", "active", "inactive", "disconnected",
            "blocked", "granted", "revoked", "running", "stopped"
        ]
        self.http_status_pool = [200, 200, 200, 201, 204, 301, 302, 304, 400, 401, 403, 404, 408, 500, 502, 503, 504]
        self.error_code_pool = [
            "404", "500", "403", "401", "503", "200", "201", "301", "400",
            "502", "504", "408", "ECONNREFUSED", "ETIMEDOUT", "ENOTFOUND",
            "EACCES", "EPERM", "ENOMEM", "1045", "1040", "1213", "1205",
            "1146", "1062", "1054", "2002", "2003", "1226"
        ]
        self.process_pool = [
            "sshd", "nginx", "apache2", "systemd", "cron", "docker", "kubelet",
            "containerd", "mysqld", "postgres", "redis-server", "prometheus",
            "named", "dhcpd", "postfix", "sendmail", "slapd", "smbd", "vsftpd",
            "sssd", "ntpd", "chronyd", "rsyslogd", "auditd", "firewalld"
        ]
        self.service_pool = [
            "SSH", "HTTP", "HTTPS", "FTP", "SMTP", "DNS", "LDAP", "RDP",
            "SMB", "NFS", "MySQL", "PostgreSQL", "Redis", "MongoDB",
            "SMTPS", "IMAPS", "POP3S", "VPN", "OpenVPN", "WireGuard",
            "SFTP", "FTPS", "Kerberos", "NTP", "SNMP", "Syslog"
        ]
        self.hostname_pool = [
            "fw-cisco-asa01", "fw-fortinet-01", "ids-snort-01", "ids-suricata-01",
            "web-nginx-01", "web-apache-01", "db-mysql-01", "db-postgres-01",
            "app-server-01", "app-server-02", "k8s-node-01", "k8s-node-02",
            "docker-host-01", "vpn-gateway-01", "mail-server-01", "dhcp-server-01",
            "dns-server-01", "ad-server-01", "backup-server-01", "monitor-01",
            "api-server-01", "api-server-02", "storage-nfs-01", "lb-haproxy-01",
            "dev-web-01", "staging-api-02", "prod-db-03", "test-server-01",
            "log-server-01", "metrics-server-01", "ci-cd-01", "build-agent-02"
        ]
        self.mac_pool = [
            "00:0c:29:ab:cd:ef", "00:50:56:c0:00:08", "00:1a:2b:3c:4d:5e",
            "08:00:27:12:34:56", "00:15:5d:78:9a:bc", "00:1b:44:11:3a:7b",
            "00:1c:42:2a:b3:c4", "00:0d:3a:1b:2c:3d", "00:25:90:5a:6b:7c",
            "00:26:bb:7a:8b:9c", "00:0a:95:9d:68:17", "00:03:ff:01:02:03",
            "00:11:22:33:44:55", "aa:bb:cc:dd:ee:ff", "52:54:00:12:34:56",
            "00:00:00:00:00:01", "3c:97:0e:12:34:56", "d4:be:d9:12:34:56"
        ]
        self.http_methods = ["GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS", "CONNECT", "TRACE"]
        self.http_paths = [
            "/api/v1/users", "/api/v1/users/{id}", "/api/v1/users/{id}/profile",
            "/api/v1/users/{id}/orders", "/api/v1/users/{id}/settings",
            "/api/v1/products", "/api/v1/products/{id}", "/api/v1/products/{id}/inventory",
            "/api/v1/products/categories", "/api/v1/products/search",
            "/api/v1/orders", "/api/v1/orders/{id}", "/api/v1/orders/{id}/items",
            "/api/v1/orders/{id}/status", "/api/v1/orders/{id}/tracking",
            "/api/v1/auth/login", "/api/v1/auth/logout", "/api/v1/auth/refresh",
            "/api/v1/auth/verify", "/api/v1/auth/reset-password",
            "/api/v1/admin/dashboard", "/api/v1/admin/users", "/api/v1/admin/roles",
            "/api/v1/admin/permissions", "/api/v1/admin/logs",
            "/api/v1/health", "/api/v1/metrics", "/api/v1/config",
            "/api/v1/reports", "/api/v1/reports/{id}", "/api/v1/reports/export",
            "/api/v1/events", "/api/v1/events/{id}", "/api/v1/events/subscribe",
            "/api/v1/alerts", "/api/v1/alerts/{id}", "/api/v1/alerts/acknowledge",
            "/api/v1/logs", "/api/v1/logs/search", "/api/v1/logs/export",
            "/api/v1/audit", "/api/v1/audit/logs", "/api/v1/audit/events",
            "/api/v1/payment", "/api/v1/payment/process", "/api/v1/payment/verify",
            "/api/v1/transactions", "/api/v1/transactions/{id}",
            "/api/v1/transactions/refund", "/api/v1/notifications",
            "/api/v1/notifications/{id}", "/api/v1/notifications/read",
            "/api/v1/files", "/api/v1/files/upload", "/api/v1/files/{id}",
            "/api/v1/files/download/{id}", "/api/v1/images", "/api/v1/images/resize",
            "/api/v2/data", "/api/v2/search", "/api/v2/analytics",
            "/graphql", "/graphql/subscriptions", "/webhook",
            "/webhook/events", "/webhook/health", "/login", "/logout",
            "/admin", "/admin/login", "/dashboard", "/dashboard/overview",
            "/profile", "/profile/edit", "/profile/security",
            "/static/css/main.css", "/static/js/app.js", "/static/js/vendor.js",
            "/static/images/logo.png", "/favicon.ico", "/robots.txt",
            "/wp-admin", "/wp-admin/index.php", "/wp-login.php",
            "/wp-content/themes/theme/style.css", "/index.php", "/about",
            "/contact", "/download", "/upload", "/docs", "/docs/api",
            "/docs/getting-started", "/status", "/healthz", "/readyz",
            "/livez", "/metrics", "/version", "/debug/pprof", "/debug/vars",
            "/api/v1/cache/flush", "/api/v1/cache/{key}", "/api/v1/rate-limit/status"
        ]
        self.http_referers = [
            "https://www.google.com", "https://www.bing.com", "https://www.baidu.com",
            "https://example.com", "https://example.com/login", "https://example.com/products",
            "https://github.com", "https://stackoverflow.com", "https://docs.example.com",
            "https://developer.example.com", "https://blog.example.com", "https://support.example.com",
            "https://api.example.com", "https://app.example.com", "https://admin.example.com"
        ]
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
            "Mozilla/5.0 (Android 13; Mobile; rv:121.0) Gecko/121.0 Firefox/121.0",
            "curl/7.88.1",
            "python-requests/2.31.0",
            "aws-cli/2.13.0 Python/3.11.6 Linux/5.15.0",
            "kube-probe/1.28",
            "ELB-HealthChecker/2.0",
            "Go-http-client/1.1",
            "PostmanRuntime/7.36.1",
            "Apache-HttpClient/4.5.14 (Java/17.0.8)",
            "okhttp/4.11.0"
        ]
        self.sql_tables = [
            "users", "orders", "products", "transactions", "sessions", "logs",
            "accounts", "customers", "invoices", "payments", "events", "alerts",
            "config", "settings", "permissions", "roles", "groups", "audit_logs",
            "api_keys", "tokens", "caches", "queues", "jobs", "tasks"
        ]
        self.sql_columns = [
            "id", "name", "email", "password", "status", "created_at", "updated_at",
            "user_id", "order_id", "product_id", "amount", "quantity", "price",
            "description", "metadata", "enabled", "active", "deleted", "expired",
            "token", "key", "secret", "hash", "salt", "session_id", "ip_address"
        ]
        self.error_messages = [
            "Connection refused",
            "Connection timed out",
            "No route to host",
            "Permission denied",
            "Authentication failed",
            "Access denied",
            "Invalid credentials",
            "Session expired",
            "Token invalid",
            "Rate limit exceeded",
            "Service unavailable",
            "Internal server error",
            "Bad gateway",
            "Gateway timeout",
            "Not found",
            "Method not allowed",
            "Bad request",
            "Unauthorized",
            "Forbidden",
            "Request timeout"
        ]
        self.attack_types = [
            "SQL injection", "XSS", "CSRF", "Brute force", "DDoS",
            "Port scan", "Phishing", "Malware", "Ransomware",
            "Zero-day exploit", "Buffer overflow", "Denial of Service",
            "Man-in-the-middle", "Credential stuffing", "Session hijacking"
        ]
        self.device_actions = [
            "blocked", "allowed", "dropped", "logged", "alerted",
            "quarantined", "terminated", "reset", "redirected",
            "inspected", "decrypted", "encrypted", "forwarded",
            "rejected", "accepted", "proxied", "monitored"
        ]

    def generate_random_ip(self, ip_type: str = "internal") -> str:
        if ip_type == "internal":
            return self.ip_pool.get_internal_ip()
        elif ip_type == "external":
            return self.ip_pool.get_external_ip()
        elif ip_type == "attacker":
            return self.ip_pool.get_attacker_ip()
        elif ip_type == "cloud_cn":
            return self.ip_pool.get_cloud_cn_ip()
        elif ip_type == "cloud_global":
            return self.ip_pool.get_cloud_global_ip()
        elif ip_type == "partner":
            return self.ip_pool.get_partner_ip()
        return self.ip_pool.get_internal_ip()

    def enable_correlation(self):
        self.correlation_context = LogCorrelationContext()

    def disable_correlation(self):
        self.correlation_context = None

    def generate_correlation_id(self) -> str:
        if not self.correlation_context:
            self.correlation_context = LogCorrelationContext()
        return self.correlation_context.trace_id

    def generate_session_id(self) -> str:
        if not self.correlation_context:
            self.correlation_context = LogCorrelationContext()
        return self.correlation_context.session_id

    def generate_trace_id(self) -> str:
        if not self.correlation_context:
            self.correlation_context = LogCorrelationContext()
        return self.correlation_context.trace_id

    def generate_span_id(self) -> str:
        if not self.correlation_context:
            self.correlation_context = LogCorrelationContext()
        return self.correlation_context.next_span_id()

    def generate_random_user(self) -> str:
        return random.choice(self.user_pool)

    def generate_random_app(self) -> str:
        return random.choice(self.app_pool)

    def generate_random_action(self) -> str:
        return random.choice(self.action_pool)

    def generate_random_status(self) -> str:
        return random.choice(self.status_pool)

    def generate_random_http_status(self) -> int:
        return random.choice(self.http_status_pool)

    def generate_random_error_code(self) -> str:
        return random.choice(self.error_code_pool)

    def generate_random_process(self) -> str:
        return random.choice(self.process_pool)

    def generate_random_service(self) -> str:
        return random.choice(self.service_pool)

    def generate_random_hostname(self) -> str:
        return random.choice(self.hostname_pool)

    def generate_random_mac(self) -> str:
        return random.choice(self.mac_pool)

    def generate_random_http_method(self) -> str:
        return random.choice(self.http_methods)

    def generate_random_http_path(self) -> str:
        path = random.choice(self.http_paths)
        if "{id}" in path:
            path = path.replace("{id}", str(random.randint(1, 10000)))
        return path

    def generate_random_http_referer(self) -> str:
        return random.choice(self.http_referers)

    def generate_random_user_agent(self) -> str:
        return random.choice(self.user_agents)

    def generate_random_sql_table(self) -> str:
        return random.choice(self.sql_tables)

    def generate_random_sql_column(self) -> str:
        return random.choice(self.sql_columns)

    def generate_random_error_message(self) -> str:
        return random.choice(self.error_messages)

    def generate_random_attack_type(self) -> str:
        return random.choice(self.attack_types)

    def generate_random_device_action(self) -> str:
        return random.choice(self.device_actions)

    def generate_random_command(self) -> str:
        commands = [
            "/bin/bash", "/usr/bin/python", "/usr/bin/git", "/usr/bin/curl",
            "/usr/bin/wget", "/usr/bin/ssh", "/usr/bin/scp", "/usr/bin/rsync",
            "/bin/ls", "/bin/cat", "/bin/rm", "/bin/cp", "/bin/mv",
            "/usr/bin/docker", "/usr/bin/kubectl", "/usr/bin/systemctl",
            "chmod", "chown", "sudo", "su", "kill", "ps", "top", "df", "free"
        ]
        return random.choice(commands)

    def generate_random_network_interface(self) -> str:
        interfaces = [
            "eth0", "eth1", "eth2", "ens33", "ens34", "ens4",
            "wlan0", "wlan1", "docker0", "br-abc123",
            "lo", "bond0", "vlan10", "vlan20", "ppp0"
        ]
        return random.choice(interfaces)

    def generate_random_protocol(self) -> str:
        protocols = ["TCP", "UDP", "ICMP", "HTTP", "HTTPS", "SSH", "FTP", "DNS", "SMTP", "TLS"]
        return random.choice(protocols)

    def generate_log_level_number(self) -> str:
        mapping = {"DEBUG": 7, "INFO": 6, "NOTICE": 5, "WARNING": 4, "ERROR": 3, "CRITICAL": 2, "ALERT": 1, "EMERGENCY": 0}
        return str(random.choice(list(mapping.values())))

    def generate_random_database(self) -> str:
        databases = ["production", "staging", "development", "test", "analytics", "logging", "backup"]
        return random.choice(databases)

    def generate_random_date(self) -> str:
        days_ago = random.randint(1, 365)
        date = datetime.now(timezone.utc) - timedelta(days=days_ago)
        return date.strftime("%Y-%m-%d")

    def generate_random_string(self, length: int = 10) -> str:
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

    def generate_random_number(self, min_val: int = 1, max_val: int = 65535) -> int:
        return random.randint(min_val, max_val)

    def generate_random_float(self, min_val: float = 0.001, max_val: float = 5.0) -> float:
        return round(random.uniform(min_val, max_val), 6)

    def generate_random_int_range(self, min_val: int, max_val: int) -> int:
        return random.randint(min_val, max_val)

    def generate_timestamp(self) -> str:
        return _timestamp_context.get_iso_format()

    def generate_timestamp_syslog(self) -> str:
        return _timestamp_context.get_syslog_format()

    def generate_timestamp_mysql(self) -> str:
        return _timestamp_context.get_mysql_format()

    HTTP_QUERY_PARAMS = {
        "page": lambda: str(random.randint(1, 50)),
        "limit": lambda: str(random.choice([10, 20, 50, 100])),
        "offset": lambda: str(random.randint(0, 500)),
        "sort": lambda: random.choice(["asc", "desc"]),
        "order_by": lambda: random.choice(["created_at", "updated_at", "id", "name"]),
        "search": lambda: ''.join(random.choices(string.ascii_lowercase, k=8)),
        "filter": lambda: random.choice(["active", "inactive", "all"]),
        "status": lambda: random.choice(["success", "failed", "pending"]),
        "start_date": lambda: (datetime.now(timezone.utc) - timedelta(days=random.randint(1, 30))).strftime("%Y-%m-%d"),
        "end_date": lambda: datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "user_id": lambda: str(random.randint(1, 10000)),
        "category": lambda: random.choice(["electronics", "clothing", "books", "food"]),
        "type": lambda: random.choice(["json", "xml", "csv"]),
        "format": lambda: random.choice(["json", "xml", "csv", "html"]),
    }

    def generate_http_request(self) -> str:
        method = self._get_realistic_http_method()
        path = self.generate_random_http_path()
        version = random.choice(["HTTP/1.1", "HTTP/2", "HTTP/1.0"])

        if random.random() > 0.6:
            path = self._add_query_params(path)

        return f"{method} {path} {version}"

    def _get_realistic_http_method(self) -> str:
        weights = [
            ("GET", 0.60),
            ("POST", 0.20),
            ("PUT", 0.08),
            ("DELETE", 0.05),
            ("PATCH", 0.04),
            ("HEAD", 0.02),
            ("OPTIONS", 0.01),
        ]
        r = random.random()
        cumulative = 0
        for method, prob in weights:
            cumulative += prob
            if r <= cumulative:
                return method
        return "GET"

    def _add_query_params(self, path: str) -> str:
        num_params = random.randint(1, 4)
        params = []

        available_params = list(self.HTTP_QUERY_PARAMS.keys())
        selected_params = random.sample(available_params, min(num_params, len(available_params)))

        for param in selected_params:
            value = self.HTTP_QUERY_PARAMS[param]()
            params.append(f"{param}={value}")

        if params:
            return f"{path}?{'&'.join(params)}"
        return path

    SQL_TABLE_RELATIONS = {
        "users": ["orders", "sessions", "accounts", "audit_logs"],
        "orders": ["users", "products", "transactions", "invoices"],
        "products": ["orders", "inventory"],
        "transactions": ["orders", "accounts", "payments"],
        "sessions": ["users"],
        "accounts": ["users", "transactions"],
        "customers": ["orders", "invoices"],
        "invoices": ["orders", "customers"],
        "payments": ["orders", "transactions"],
        "events": ["alerts"],
        "alerts": ["events"],
        "audit_logs": ["users", "events"]
    }

    SQL_AGGREGATE_FUNCTIONS = ["COUNT", "SUM", "AVG", "MIN", "MAX", "COUNT(DISTINCT"]
    SQL_JOIN_TYPES = ["INNER JOIN", "LEFT JOIN", "RIGHT JOIN"]

    def generate_sql_query(self) -> str:
        query_types = [
            self._generate_select_query,
            self._generate_insert_query,
            self._generate_update_query,
            self._generate_delete_query,
            self._generate_aggregate_query,
            self._generate_join_query,
            self._generate_subquery,
            self._generate_complex_where,
        ]
        return random.choice(query_types)()

    def _generate_select_query(self) -> str:
        table = self.generate_random_sql_table()
        columns = random.sample(self.sql_columns, random.randint(1, 5))
        where_col = self.generate_random_sql_column()
        where_val = self._get_sql_value(where_col)
        limit = random.randint(1, 100) if random.random() > 0.3 else None

        query = f"SELECT {', '.join(columns)} FROM {table}"
        if random.random() > 0.4:
            query += f" WHERE {where_col} = {where_val}"
        if random.random() > 0.5:
            query += f" ORDER BY {self.generate_random_sql_column()} DESC"
        if limit:
            query += f" LIMIT {limit}"
        return query

    def _generate_insert_query(self) -> str:
        table = self.generate_random_sql_table()
        columns = random.sample([c for c in self.sql_columns if c not in ["id", "created_at", "updated_at"]],
                              random.randint(2, 6))
        values = [self._get_sql_value(col) for col in columns]
        return f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({', '.join(values)})"

    def _generate_update_query(self) -> str:
        table = self.generate_random_sql_table()
        set_col = self.generate_random_sql_column()
        set_val = self._get_sql_value(set_col)
        where_col = self.generate_random_sql_column()
        where_val = self._get_sql_value(where_col)
        return f"UPDATE {table} SET {set_col} = {set_val} WHERE {where_col} = {where_val}"

    def _generate_delete_query(self) -> str:
        table = self.generate_random_sql_table()
        where_col = self.generate_random_sql_column()
        where_val = self._get_sql_value(where_col)
        return f"DELETE FROM {table} WHERE {where_col} = {where_val}"

    def _generate_aggregate_query(self) -> str:
        table = self.generate_random_sql_table()
        agg_func = random.choice(self.SQL_AGGREGATE_FUNCTIONS)
        agg_col = self.generate_random_sql_column()
        group_col = self.generate_random_sql_column()

        if agg_func == "COUNT(DISTINCT":
            query = f"SELECT {agg_func} {agg_col}) as count FROM {table}"
        else:
            query = f"SELECT {agg_func}({agg_col}) as value FROM {table}"

        if random.random() > 0.3:
            query += f" GROUP BY {group_col}"
            if random.random() > 0.5:
                having_val = random.randint(1, 100)
                query += f" HAVING COUNT(*) > {having_val}"
        return query

    def _generate_join_query(self) -> str:
        table1 = self.generate_random_sql_table()
        related_tables = self.SQL_TABLE_RELATIONS.get(table1, self.sql_tables)
        table2 = random.choice(related_tables) if related_tables else self.generate_random_sql_table()

        join_type = random.choice(self.SQL_JOIN_TYPES)
        columns = random.sample(self.sql_columns, random.randint(2, 4))

        query = f"SELECT {', '.join(columns)} FROM {table1} {join_type} {table2} ON {table1}.id = {table2}.{self._get_foreign_key(table1)}"
        if random.random() > 0.4:
            where_col = self.generate_random_sql_column()
            where_val = self._get_sql_value(where_col)
            query += f" WHERE {where_col} = {where_val}"
        return query

    def _generate_subquery(self) -> str:
        table = self.generate_random_sql_table()
        sub_table = self.generate_random_sql_table()
        return f"""SELECT * FROM {table}
WHERE id IN (SELECT {self.generate_random_sql_column()} FROM {sub_table} WHERE {self.generate_random_sql_column()} > {random.randint(100, 1000)})"""

    def _generate_complex_where(self) -> str:
        table = self.generate_random_sql_table()
        conditions = []
        operators = ["=", ">", "<", ">=", "<=", "LIKE", "IN"]

        for _ in range(random.randint(2, 4)):
            col = self.generate_random_sql_column()
            op = random.choice(operators)
            if op == "LIKE":
                val = f"'{self.generate_random_string(5)}%'"
            elif op == "IN":
                val = f"({', '.join([str(random.randint(1, 100)) for _ in range(3)])})"
            else:
                val = self._get_sql_value(col)
            conditions.append(f"{col} {op} {val}")

        logic_ops = ["AND", "OR"]
        where_clause = " WHERE " + f" {random.choice(logic_ops)} ".join(conditions)
        return f"SELECT * FROM {table}{where_clause}"

    def _get_sql_value(self, column_name: str) -> str:
        if column_name in ["id", "user_id", "order_id", "product_id", "quantity", "amount", "price"]:
            return str(random.randint(1, 100000))
        elif column_name in ["status", "enabled", "active", "deleted", "expired"]:
            return random.choice(["0", "1", "TRUE", "FALSE"])
        elif column_name in ["email", "name", "description"]:
            return f"'{self.generate_random_string(15)}'"
        elif column_name in ["created_at", "updated_at"]:
            return f"'{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}'"
        elif column_name in ["token", "key", "secret", "hash", "salt"]:
            return f"'{self.generate_random_string(32)}'"
        else:
            return str(random.randint(1, 1000))

    def _get_foreign_key(self, table_name: str) -> str:
        return f"{table_name}_id" if table_name != "users" else "user_id"

    def generate_field_value(self, field_name: str, template: LogTemplate) -> str:
        field_map = {
            "{ip}": self.generate_random_ip,
            "{internal_ip}": lambda: self.generate_random_ip("internal"),
            "{external_ip}": lambda: self.generate_random_ip("external"),
            "{attacker_ip}": lambda: self.generate_random_ip("attacker"),
            "{cloud_cn_ip}": lambda: self.generate_random_ip("cloud_cn"),
            "{cloud_global_ip}": lambda: self.generate_random_ip("cloud_global"),
            "{partner_ip}": lambda: self.generate_random_ip("partner"),
            "{user}": self.generate_random_user,
            "{app}": self.generate_random_app,
            "{action}": self.generate_random_action,
            "{status}": self.generate_random_status,
            "{random_status}": lambda: str(self.generate_random_http_status()),
            "{realistic_http_status}": lambda: str(RealisticDistribution.get_http_status()),
            "{realistic_log_level}": RealisticDistribution.get_log_level,
            "{realistic_error}": lambda: ErrorMessageGenerator.generate() if RealisticDistribution.should_generate_error() else "success",
            "{error_type}": RealisticDistribution.get_error_type,
            "{error_code}": self.generate_random_error_code,
            "{process}": self.generate_random_process,
            "{service}": self.generate_random_service,
            "{timestamp}": self.generate_timestamp,
            "{timestamp_syslog}": self.generate_timestamp_syslog,
            "{timestamp_mysql}": self.generate_timestamp_mysql,
            "{timestamp_rfc3339}": lambda: TimestampContext.get_instance().get_rfc3339(),
            "{uuid}": lambda: str(uuid.uuid4()),
            "{trace_id}": self.generate_trace_id,
            "{session_id}": self.generate_session_id,
            "{span_id}": self.generate_span_id,
            "{correlation_id}": lambda: self.correlation_context.correlation_id if self.correlation_context else str(uuid.uuid4()),
            "{random_str}": lambda: self.generate_random_string(),
            "{random_num}": lambda: str(self.generate_random_number(1, 65535)),
            "{random_float}": lambda: str(self.generate_random_float()),
            "{random_int_1_10}": lambda: str(self.generate_random_int_range(1, 10)),
            "{random_int_1_5}": lambda: str(self.generate_random_int_range(1, 5)),
            "{random_int_1_20}": lambda: str(self.generate_random_int_range(1, 20)),
            "{random_int_1_100}": lambda: str(self.generate_random_int_range(1, 100)),
            "{random_int_1_1000}": lambda: str(self.generate_random_int_range(1, 1000)),
            "{random_int_1_100000}": lambda: str(self.generate_random_int_range(1, 100000)),
            "{random_int_100_10000}": lambda: str(self.generate_random_int_range(100, 10000)),
            "{random_int_1000_10000}": lambda: str(self.generate_random_int_range(1000, 10000)),
            "{random_int_1_400}": lambda: str(self.generate_random_int_range(1, 400)),
            "{random_int_1_48}": lambda: str(self.generate_random_int_range(1, 48)),
            "{random_int_1_4096}": lambda: str(self.generate_random_int_range(1, 4096)),
            "{random_int_1_10000}": lambda: str(self.generate_random_int_range(1, 10000)),
            "{random_int_1_25}": lambda: str(self.generate_random_int_range(1, 25)),
            "{random_int_100_999}": lambda: str(self.generate_random_int_range(100, 999)),
            "{random_int_1_65535}": lambda: str(self.generate_random_int_range(1, 65535)),
            "{random_int_1000_65535}": lambda: str(self.generate_random_int_range(1000, 65535)),
            "{random_int_10000_99999}": lambda: str(self.generate_random_int_range(10000, 99999)),
            "{random_int_100000_999999}": lambda: str(self.generate_random_int_range(100000, 999999)),
            "{random_int_10000_1000000}": lambda: str(self.generate_random_int_range(10000, 1000000)),
            "{random_int_100000000000_999999999999}": lambda: str(self.generate_random_int_range(100000000000, 999999999999)),
            "{level}": lambda: template.level.value,
            "{device_type}": lambda: template.device_type.value,
            "{hostname}": self.generate_random_hostname,
            "{mac}": self.generate_random_mac,
            "{http_request}": self.generate_http_request,
            "{http_method}": self.generate_random_http_method,
            "{http_path}": self.generate_random_http_path,
            "{http_referer}": self.generate_random_http_referer,
            "{user_agent}": self.generate_random_user_agent,
            "{sql_query}": self.generate_sql_query,
            "{sql_table}": self.generate_random_sql_table,
            "{sql_column}": self.generate_random_sql_column,
            "{error_message}": self.generate_random_error_message,
            "{realistic_error_message}": lambda: ErrorMessageGenerator.generate(),
            "{attack_type}": self.generate_random_attack_type,
            "{device_action}": self.generate_random_device_action,
            "{unix_timestamp}": lambda: str(int(datetime.now(timezone.utc).timestamp())),
            "{business_hour_factor}": lambda: str(RealisticDistribution.get_load_factor(
                TimestampContext.get_instance().get_hour_of_day(),
                TimestampContext.get_instance().get_day_of_week()
            )),
            "{file_operation}": RealisticDistribution.get_file_operation,
            "{is_business_hours}": lambda: str(TimestampContext.get_instance().is_business_hours()),
            "{is_weekend}": lambda: str(TimestampContext.get_instance().is_weekend()),
            "{day_of_week}": lambda: str(TimestampContext.get_instance().get_day_of_week()),
            "{hour_of_day}": lambda: str(TimestampContext.get_instance().get_hour_of_day()),
            "{command}": self.generate_random_command,
            "{network_interface}": self.generate_random_network_interface,
            "{protocol}": self.generate_random_protocol,
            "{level_num}": self.generate_log_level_number,
            "{database}": self.generate_random_database,
            "{random_date}": self.generate_random_date,
            "{random_int_0_16}": lambda: str(self.generate_random_int_range(0, 16)),
            "{random_int_0_60}": lambda: str(self.generate_random_int_range(0, 60)),
            "{random_int_0_100}": lambda: str(self.generate_random_int_range(0, 100)),
            "{random_int_0_1000}": lambda: str(self.generate_random_int_range(0, 1000)),
            "{random_int_80_100}": lambda: str(self.generate_random_int_range(80, 100)),
            "{random_int_60_3600}": lambda: str(self.generate_random_int_range(60, 3600)),
            "{random_int_3600_86400}": lambda: str(self.generate_random_int_range(3600, 86400)),
            "{random_int_100_1000}": lambda: str(self.generate_random_int_range(100, 1000)),
            "{random_int_1000_99999}": lambda: str(self.generate_random_int_range(1000, 99999)),
            "{random_int_1000000_9999999}": lambda: str(self.generate_random_int_range(1000000, 9999999)),
            "{random_int_1000000_10000000}": lambda: str(self.generate_random_int_range(1000000, 10000000)),
        }

        if field_name in field_map:
            return field_map[field_name]()

        if field_name.startswith("{custom_") and field_name.endswith("}"):
            custom_key = field_name[8:-1]
            if custom_key in template.fields:
                custom_values = template.fields.get(custom_key, [])
                if isinstance(custom_values, list) and custom_values:
                    return random.choice(custom_values)
                return str(custom_values)

        return field_name

    def generate_log(self, template: LogTemplate) -> str:
        content = template.template

        import re
        pattern = r"\{[\w_]+\}"
        matches = re.findall(pattern, content)

        for match in matches:
            value = self.generate_field_value(match, template)
            content = content.replace(match, value, 1)

        return self._format_content(content, template)

    def _format_content(self, content: str, template: LogTemplate) -> str:
        log_type = template.log_type

        if log_type == LogType.KVP:
            lines = [line.strip() for line in content.split('\n') if line.strip()]
            formatted = []
            for line in lines:
                parts = line.split()
                formatted.append(' '.join(parts))
            return '\n'.join(formatted)

        elif log_type == LogType.GELF:
            import json
            ts_ctx = TimestampContext.get_instance()
            gelf = {
                "version": "1.1",
                "host": self.generate_random_hostname(),
                "short_message": content[:200],
                "full_message": content,
                "timestamp": time.time(),
                "level": self._gelf_level(template.level.value),
                "_log_type": template.log_type.value,
                "_device_type": template.device_type.value,
                "_trace_id": self.generate_trace_id() if self.correlation_context else str(uuid.uuid4()),
            }
            return json.dumps(gelf)

        elif log_type == LogType.APACHE_CLF:
            return content

        elif log_type == LogType.SYSLOG:
            import re
            has_timestamp = bool(re.match(
                r'^(\d{4}-\d{2}-\d{2}|'
                r'[A-Z][a-z]{2}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2}|'
                r'[A-Z][a-z]{2}\s+\d{1,2}\s+\d{4})', content.strip()
            ))
            if has_timestamp:
                return content
            ts = TimestampContext.get_instance().get_syslog_format()
            hostname = self.generate_random_hostname()
            return f"{ts} {hostname} {content}"

        elif log_type == LogType.RFC5424:
            ts_ctx = TimestampContext.get_instance()
            timestamp = ts_ctx.get_rfc3339()
            hostname = self.generate_random_hostname()
            app_name = self.generate_random_app()
            proc_id = self.generate_random_number(1, 65535)
            msg_id = self.generate_random_string(8)
            facility = random.randint(0, 23)
            severity = self._rfc5424_severity(template.level.value)
            priority = (facility * 8) + severity

            structured_data = self._generate_structured_data()

            return f"<{priority}>1 {timestamp} {hostname} {app_name} {proc_id} {msg_id} {structured_data} {content}"

        elif log_type == LogType.CEF:
            return content

        elif log_type == LogType.LEEF:
            return content

        elif log_type == LogType.JSON:
            return content

        elif log_type == LogType.WINDOWS_EVENT:
            return content

        return content

    @staticmethod
    def _gelf_level(level: str) -> int:
        mapping = {"DEBUG": 7, "INFO": 6, "WARNING": 4, "ERROR": 3, "CRITICAL": 2}
        return mapping.get(level.upper(), 6)

    @staticmethod
    def _rfc5424_severity(level: str) -> int:
        mapping = {
            "DEBUG": 7,
            "INFO": 6,
            "NOTICE": 5,
            "WARNING": 4,
            "ERROR": 3,
            "CRITICAL": 2,
            "ALERT": 1,
            "EMERGENCY": 0
        }
        return mapping.get(level.upper(), 6)

    def _generate_structured_data(self) -> str:
        sd_elements = []

        if random.random() > 0.3:
            sd_elements.append(f'[origin@12345 ip="{self.generate_random_ip()}" host="{self.generate_random_hostname()}"]')

        if random.random() > 0.5:
            sd_elements.append(f'[meta@12345 trace_id="{self.generate_trace_id()}" session_id="{self.generate_session_id()}"]')

        if random.random() > 0.6:
            sd_elements.append(f'[event@12345 id="{self.generate_random_number(1, 100000)}" type="log"]')

        if sd_elements:
            return ' '.join(sd_elements)
        return "-"

    def generate_batch_logs(self, template: LogTemplate, count: int) -> list:
        logs = []
        for _ in range(count):
            log_content = self.generate_log(template)
            logs.append({
                "content": log_content,
                "timestamp": self.generate_timestamp(),
                "level": template.level.value,
                "device_type": template.device_type.value,
                "template_id": template.id,
                "trace_id": self.generate_trace_id() if self.correlation_context else None,
                "session_id": self.generate_session_id() if self.correlation_context else None,
            })
        return logs

    def generate_time_based_logs(self, template: LogTemplate, count: int,
                                 start_hour: int = 0, end_hour: int = 24,
                                 business_hours: tuple = (9, 18)) -> list[dict]:
        logs = []
        hour_range = end_hour - start_hour

        for i in range(count):
            progress = i / max(count - 1, 1)
            hour_of_day = start_hour + int(progress * hour_range)

            in_business = business_hours[0] <= hour_of_day < business_hours[1]

            if in_business:
                weight = random.uniform(0.8, 1.0)
            elif hour_of_day >= 0 and hour_of_day < 6:
                weight = random.uniform(0.05, 0.2)
            else:
                weight = random.uniform(0.3, 0.6)

            if random.random() > weight:
                continue

            log_content = self.generate_log(template)
            ts = datetime.now(timezone.utc) - timedelta(hours=24 - hour_of_day) + timedelta(
                seconds=int(progress * 3600 * hour_range + random.randint(0, 3600)))

            logs.append({
                "content": log_content,
                "timestamp": ts.isoformat(),
                "level": template.level.value,
                "device_type": template.device_type.value,
                "template_id": template.id,
                "hour": hour_of_day,
                "business_hours": in_business,
            })

        return logs

    def generate_burst_logs(self, template: LogTemplate, burst_count: int = 100,
                            burst_duration_sec: float = 5.0, bursts: int = 3,
                            interval_between_bursts_sec: float = 10.0) -> list[dict]:

        logs = []
        burst_interval_ms = (burst_duration_sec * 1000) / max(burst_count, 1)

        for b in range(bursts):
            start_ts = datetime.now(timezone.utc) + timedelta(seconds=b * interval_between_bursts_sec)

            for i in range(burst_count):
                log_content = self.generate_log(template)
                ts = start_ts + timedelta(milliseconds=i * burst_interval_ms)

                logs.append({
                    "content": log_content,
                    "timestamp": ts.isoformat(),
                    "level": template.level.value,
                    "device_type": template.device_type.value,
                    "template_id": template.id,
                    "burst_id": b + 1,
                    "burst_index": i + 1,
                    "total_bursts": bursts,
                })

        return logs

    def generate_anomaly_logs(self, template: LogTemplate, count: int,
                              anomaly_rate: float = 0.15) -> list[dict]:
        anomaly_types = ["truncated", "malformed_json", "missing_field", "special_chars",
                         "timestamp_future", "timestamp_past", "empty_content", "oversized_field"]
        logs = []

        for i in range(count):
            if random.random() < anomaly_rate:
                anomaly = random.choice(anomaly_types)
                log_content = self.generate_log(template)

                if anomaly == "truncated":
                    cut = random.randint(len(log_content) // 3, len(log_content) * 2 // 3)
                    log_content = log_content[:cut]
                elif anomaly == "malformed_json":
                    if template.log_type in (LogType.JSON, LogType.GELF):
                        log_content = log_content[:-random.randint(1, 5)] + "CORRUPTED"
                elif anomaly == "missing_field":
                    log_content = log_content.replace(":", ": ", 1).replace(":  ", ": ")
                elif anomaly == "special_chars":
                    special = random.choice(["\x00", "\r\n\r\n", "\uFFFD", "\n\n\n", "\\x00"])
                    pos = random.randint(0, max(len(log_content) - 1, 0))
                    log_content = log_content[:pos] + special + log_content[pos:]
                elif anomaly == "timestamp_future":
                    log_content = log_content[:10] + "2099-12-31" + log_content[20:]
                elif anomaly == "timestamp_past":
                    log_content = log_content[:10] + "1970-01-01" + log_content[20:]
                elif anomaly == "empty_content":
                    log_content = ""
                elif anomaly == "oversized_field":
                    log_content = log_content + " " + "X" * random.randint(500, 2000)

                logs.append({
                    "content": log_content,
                    "timestamp": self.generate_timestamp(),
                    "level": template.level.value,
                    "device_type": template.device_type.value,
                    "template_id": template.id,
                    "anomaly": anomaly,
                    "is_anomaly": True,
                })
            else:
                log_content = self.generate_log(template)
                logs.append({
                    "content": log_content,
                    "timestamp": self.generate_timestamp(),
                    "level": template.level.value,
                    "device_type": template.device_type.value,
                    "template_id": template.id,
                    "is_anomaly": False,
                })

        return logs

    def generate_attack_scenario(self, scenario_type: str, target_ip: str = None) -> list[dict]:
        if target_ip is None:
            target_ip = self.ip_pool.get_internal_ip()
        attacker_ip = self.ip_pool.get_attacker_ip()

        self.enable_correlation()
        scenario_id = str(uuid.uuid4())
        logs = []

        if scenario_type == AttackScenarioGenerator.PORT_SCAN:
            config = AttackScenarioGenerator.SCENARIO_TEMPLATES[AttackScenarioGenerator.PORT_SCAN]
            for port in random.sample(config["target_ports"], min(len(config["target_ports"]), random.randint(5, 15))):
                logs.append({
                    "scenario_id": scenario_id,
                    "scenario_type": scenario_type,
                    "trace_id": self.generate_trace_id(),
                    "timestamp": self.generate_timestamp(),
                    "level": config["severity"],
                    "src_ip": attacker_ip,
                    "dst_ip": target_ip,
                    "dst_port": port,
                    "action": "detected",
                    "description": f"Port scan detected from {attacker_ip} to {target_ip}:{port}",
                })

        elif scenario_type == AttackScenarioGenerator.BRUTEFORCE:
            config = AttackScenarioGenerator.SCENARIO_TEMPLATES[AttackScenarioGenerator.BRUTEFORCE]
            service = config["target_service"]
            for i in range(random.randint(config["events_range"][0], config["events_range"][1])):
                logs.append({
                    "scenario_id": scenario_id,
                    "scenario_type": scenario_type,
                    "trace_id": self.generate_trace_id(),
                    "timestamp": self.generate_timestamp(),
                    "level": config["severity"],
                    "src_ip": attacker_ip,
                    "dst_ip": target_ip,
                    "service": service,
                    "port": 22 if service == "SSH" else 443,
                    "username": random.choice(self.user_pool),
                    "action": "failed" if i < random.randint(5, 15) else "success",
                    "description": f"Bruteforce {service} attempt from {attacker_ip}",
                })

        elif scenario_type == AttackScenarioGenerator.EXPLOIT:
            config = AttackScenarioGenerator.SCENARIO_TEMPLATES[AttackScenarioGenerator.EXPLOIT]
            exploit_type = random.choice(config["exploit_types"])
            for i in range(random.randint(config["events_range"][0], config["events_range"][1])):
                logs.append({
                    "scenario_id": scenario_id,
                    "scenario_type": scenario_type,
                    "trace_id": self.generate_trace_id(),
                    "timestamp": self.generate_timestamp(),
                    "level": config["severity"],
                    "src_ip": attacker_ip,
                    "dst_ip": target_ip,
                    "exploit_type": exploit_type,
                    "action": "blocked" if i < random.randint(1, 5) else "exploited",
                    "description": f"{exploit_type} attempt from {attacker_ip} to {target_ip}",
                })

        elif scenario_type == AttackScenarioGenerator.DATA_EXFILTRATION:
            config = AttackScenarioGenerator.SCENARIO_TEMPLATES[AttackScenarioGenerator.DATA_EXFILTRATION]
            data_type = random.choice(config["data_types"])
            for i in range(random.randint(config["events_range"][0], config["events_range"][1])):
                logs.append({
                    "scenario_id": scenario_id,
                    "scenario_type": scenario_type,
                    "trace_id": self.generate_trace_id(),
                    "timestamp": self.generate_timestamp(),
                    "level": config["severity"],
                    "src_ip": target_ip,
                    "dst_ip": attacker_ip,
                    "data_type": data_type,
                    "bytes_sent": random.randint(1024, 10000000),
                    "action": "completed",
                    "description": f"Data exfiltration: {data_type} from {target_ip} to {attacker_ip}",
                })

        elif scenario_type == AttackScenarioGenerator.BACKDOOR:
            config = AttackScenarioGenerator.SCENARIO_TEMPLATES[AttackScenarioGenerator.BACKDOOR]
            backdoor_type = random.choice(config["backdoor_types"])
            for i in range(random.randint(config["events_range"][0], config["events_range"][1])):
                phase = "install" if i < 3 else "active" if i < random.randint(5, 15) else "c2_conn"
                logs.append({
                    "scenario_id": scenario_id,
                    "scenario_type": scenario_type,
                    "trace_id": self.generate_trace_id(),
                    "timestamp": self.generate_timestamp(),
                    "level": config["severity"],
                    "src_ip": attacker_ip,
                    "dst_ip": target_ip,
                    "backdoor_type": backdoor_type,
                    "phase": phase,
                    "port": random.choice([443, 8080, 8443, 4444, 1337]),
                    "action": "installed" if phase == "install" else "beaconing" if phase == "c2_conn" else "active",
                    "description": f"Backdoor {backdoor_type} {phase} from {attacker_ip} to {target_ip}",
                })

        elif scenario_type == AttackScenarioGenerator.LATERAL_MOVEMENT:
            config = AttackScenarioGenerator.SCENARIO_TEMPLATES[AttackScenarioGenerator.LATERAL_MOVEMENT]
            technique = random.choice(config["techniques"])
            internal_targets = [self.ip_pool.get_internal_ip() for _ in range(random.randint(2, 5))]
            for i in range(random.randint(config["events_range"][0], config["events_range"][1])):
                target = random.choice(internal_targets)
                logs.append({
                    "scenario_id": scenario_id,
                    "scenario_type": scenario_type,
                    "trace_id": self.generate_trace_id(),
                    "timestamp": self.generate_timestamp(),
                    "level": config["severity"],
                    "src_ip": attacker_ip if i < 2 else internal_targets[i % len(internal_targets)],
                    "dst_ip": target,
                    "technique": technique,
                    "hop": i + 1,
                    "protocol": random.choice(["SMB", "RDP", "WinRM", "WMI"]),
                    "action": "recon" if i < random.randint(2, 6) else "compromised",
                    "description": f"Lateral movement via {technique} from {attacker_ip} -> {target}",
                })

        elif scenario_type == AttackScenarioGenerator.PRIVILEGE_ESCALATION:
            config = AttackScenarioGenerator.SCENARIO_TEMPLATES[AttackScenarioGenerator.PRIVILEGE_ESCALATION]
            technique = random.choice(config["techniques"])
            for i in range(random.randint(config["events_range"][0], config["events_range"][1])):
                target = target_ip if i == 0 else self.ip_pool.get_internal_ip()
                logs.append({
                    "scenario_id": scenario_id,
                    "scenario_type": scenario_type,
                    "trace_id": self.generate_trace_id(),
                    "timestamp": self.generate_timestamp(),
                    "level": config["severity"],
                    "src_ip": attacker_ip,
                    "dst_ip": target,
                    "technique": technique,
                    "initial_user": random.choice(self.user_pool),
                    "target_user": "root" if random.random() > 0.5 else "Administrator",
                    "action": "attempt" if i < random.randint(3, 8) else "escalated",
                    "description": f"Privilege escalation via {technique} on {target}",
                })

        return logs
