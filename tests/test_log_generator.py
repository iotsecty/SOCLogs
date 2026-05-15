from src.schemas.log import DeviceType, LogLevel, LogTemplate, LogType
from src.utils.log_generator import LogGenerator


class TestLogGenerator:
    def test_generate_random_ip(self):
        generator = LogGenerator()
        ip = generator.generate_random_ip()
        assert ip is not None
        assert isinstance(ip, str)
        parts = ip.split('.')
        assert len(parts) == 4

    def test_generate_random_user(self):
        generator = LogGenerator()
        user = generator.generate_random_user()
        assert user is not None
        assert isinstance(user, str)

    def test_generate_timestamp(self):
        generator = LogGenerator()
        timestamp = generator.generate_timestamp()
        assert timestamp is not None
        assert isinstance(timestamp, str)
        assert len(timestamp) > 0

    def test_generate_log_with_template(self):
        template = LogTemplate(
            name="Test Template",
            log_type=LogType.SYSLOG,
            device_type=DeviceType.SERVER,
            level=LogLevel.INFO,
            template="{timestamp_syslog} {hostname} {process}[{random_num}]: {user} {action} {status}"
        )
        template.id = "test-template-id"

        generator = LogGenerator()
        log_content = generator.generate_log(template)

        assert log_content is not None
        assert isinstance(log_content, str)
        assert len(log_content) > 0

    def test_generate_batch_logs(self):
        template = LogTemplate(
            name="Test Template",
            log_type=LogType.JSON,
            device_type=DeviceType.APPLICATION,
            level=LogLevel.INFO,
            template='{"timestamp":"{timestamp}","level":"{level}","user":"{user}"}'
        )
        template.id = "test-template-id"

        generator = LogGenerator()
        logs = generator.generate_batch_logs(template, 10)

        assert len(logs) == 10
        for log in logs:
            assert "content" in log
            assert "timestamp" in log
            assert "level" in log
            assert "device_type" in log
