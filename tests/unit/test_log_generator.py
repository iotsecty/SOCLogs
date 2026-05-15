import pytest

from src.schemas.log import DeviceType, LogLevel, LogTemplate, LogType
from src.utils.log_generator import LogGenerator


@pytest.fixture
def log_generator():
    return LogGenerator()


@pytest.fixture
def sample_template():
    return LogTemplate(
        name="Test Template",
        log_type=LogType.SYSLOG,
        device_type=DeviceType.SERVER,
        level=LogLevel.INFO,
        template="{timestamp_syslog} {hostname} {user} {action}"
    )


class TestLogGenerator:

    def test_generate_log(self, log_generator, sample_template):
        """测试生成单条日志"""
        log = log_generator.generate_log(sample_template)
        assert isinstance(log, str)
        assert len(log) > 0
        print(f"生成的日志: {log}")

    def test_generate_batch_logs(self, log_generator, sample_template):
        """测试批量生成日志"""
        count = 5
        logs = log_generator.generate_batch_logs(sample_template, count)
        assert len(logs) == count
        for log_entry in logs:
            assert "content" in log_entry
            assert "timestamp" in log_entry
            assert "level" in log_entry
            assert "device_type" in log_entry

    def test_placeholder_replacement(self, log_generator, sample_template):
        """测试占位符替换"""
        log = log_generator.generate_log(sample_template)
        assert log != sample_template.template
        assert "{" not in log
        assert "}" not in log

    def test_random_ip(self, log_generator):
        """测试随机IP生成"""
        ip = log_generator.generate_random_ip()
        assert isinstance(ip, str)
        assert len(ip.split(".")) == 4

    def test_random_hostname(self, log_generator):
        """测试随机主机名生成"""
        hostname = log_generator.generate_random_hostname()
        assert isinstance(hostname, str)
        assert len(hostname) > 0

    def test_timestamp_format(self, log_generator):
        """测试时间戳格式"""
        ts1 = log_generator.generate_timestamp()
        ts2 = log_generator.generate_timestamp_syslog()
        assert len(ts1) > 0
        assert len(ts2) > 0
        assert "T" in ts1  # ISO 格式

    def test_http_request_generation(self, log_generator):
        """测试HTTP请求生成"""
        req = log_generator.generate_http_request()
        assert isinstance(req, str)
        assert "HTTP" in req
        print(f"生成的HTTP请求: {req}")

    def test_sql_query_generation(self, log_generator):
        """测试SQL查询生成"""
        query = log_generator.generate_sql_query()
        assert isinstance(query, str)
        assert len(query) > 0
        print(f"生成的SQL查询: {query}")

    def test_custom_field_replacement(self, log_generator):
        template = LogTemplate(
            name="Custom Template",
            log_type=LogType.SYSLOG,
            device_type=DeviceType.SERVER,
            level=LogLevel.INFO,
            template="{custom_env}",
            fields={"env": ["prod", "staging", "dev"]}
        )
        log = log_generator.generate_log(template)
        assert isinstance(log, str)
        assert any(v in log for v in ["prod", "staging", "dev"])

    def test_random_number_range(self, log_generator):
        """测试随机数字范围"""
        num = log_generator.generate_random_number(100, 200)
        assert isinstance(num, int)
        assert 100 <= num <= 200

    def test_random_string_length(self, log_generator):
        """测试随机字符串长度"""
        s = log_generator.generate_random_string(20)
        assert isinstance(s, str)
        assert len(s) == 20
