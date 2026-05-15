import json
import uuid

from sqlalchemy.orm import Session

from src.models.log_models import (
    AuditLogDB,
    LogSendTaskDB,
    LogTemplateDB,
    ScheduledTaskDB,
    SentLogDB,
    TemplateVersionDB,
    TestResultDB,
    TransportConfigDB,
)
from src.schemas.log import (
    DeviceType,
    LogLevel,
    LogSendTask,
    LogTemplate,
    LogType,
    SendMode,
    TestResult,
    TransportConfig,
    TransportProtocol,
)


class DBStorage:
    def __init__(self):
        from src.storage.database import create_tables
        create_tables()
        self._load_default_data()

    def _convert_template_db_to_schema(self, db_template: LogTemplateDB) -> LogTemplate:
        fields = {}
        if db_template.fields:
            try:
                fields = json.loads(db_template.fields)
            except Exception:
                fields = {}

        return LogTemplate(
            id=db_template.id,
            name=db_template.name,
            log_type=LogType(db_template.log_type.value),
            device_type=DeviceType(db_template.device_type.value),
            level=LogLevel(db_template.level.value),
            template=db_template.template,
            description=db_template.description,
            fields=fields,
            enabled=db_template.enabled
        )

    def _convert_template_schema_to_db(self, template: LogTemplate) -> LogTemplateDB:
        return LogTemplateDB(
            id=template.id or str(uuid.uuid4()),
            name=template.name,
            log_type=LogType(template.log_type.value),
            device_type=DeviceType(template.device_type.value),
            level=LogLevel(template.level.value),
            template=template.template,
            description=template.description,
            fields=json.dumps(template.fields) if template.fields else None,
            enabled=template.enabled
        )

    def _convert_transport_db_to_schema(self, db_transport: TransportConfigDB) -> TransportConfig:
        return TransportConfig(
            id=db_transport.id,
            name=db_transport.name,
            protocol=TransportProtocol(db_transport.protocol.value),
            host=db_transport.host,
            port=db_transport.port,
            timeout=db_transport.timeout,
            buffer_size=db_transport.buffer_size,
            enabled=db_transport.enabled
        )

    def _convert_transport_schema_to_db(self, transport: TransportConfig) -> TransportConfigDB:
        return TransportConfigDB(
            id=transport.id or str(uuid.uuid4()),
            name=transport.name,
            protocol=TransportProtocol(transport.protocol.value),
            host=transport.host,
            port=transport.port,
            timeout=transport.timeout,
            buffer_size=transport.buffer_size,
            enabled=transport.enabled
        )

    def _load_default_data(self):
        from src.storage.database import SessionLocal
        db = SessionLocal()
        try:
            if db.query(LogTemplateDB).count() == 0:
                default_templates = [
                    {"name": "Cisco ASA 防火墙流量日志", "log_type": "syslog", "device_type": "firewall", "level": "WARNING", "template": "{timestamp_syslog} {hostname} %ASA-{random_int_1_10}-{random_int_100_10000}: {device_action} protocol {random_str} src {ip}/{random_num} dst {ip}/{random_num} by access-group \"outside_access_in\"", "description": "Cisco ASA防火墙流量日志", "fields": {}},
                    {"name": "Cisco ASA 入侵防御日志", "log_type": "syslog", "device_type": "firewall", "level": "CRITICAL", "template": "{timestamp_syslog} {hostname} %ASA-1-106021: Deny protocol {random_str} reverse path check spoofed packet from {ip} to {ip} on interface {random_str}", "description": "Cisco ASA反欺骗检测日志", "fields": {}},
                    {"name": "Cisco ASA VPN日志", "log_type": "syslog", "device_type": "firewall", "level": "WARNING", "template": "{timestamp_syslog} {hostname} %ASA-{random_int_1_10}-713123: Group = {user}, IP = {ip}, {error_message}", "description": "Cisco ASA VPN连接日志", "fields": {}},
                    {"name": "Fortinet FortiGate 流量日志", "log_type": "syslog", "device_type": "firewall", "level": "INFO", "template": "{timestamp_syslog} {hostname} date={timestamp_mysql} time={timestamp_syslog} type=traffic subtype=local level=information vd=root srcip={ip} srcport={random_num} srcintf=\"port{random_int_1_10}\" dstip={ip} dstport={random_num} dstintf=\"port{random_int_1_10}\" sessionid={random_int_100_10000} proto={random_int_1_20} action={device_action} duration={random_int_1_1000} sentbyte={random_int_100_10000} rcvdbyte={random_int_100_10000}", "description": "Fortinet FortiGate流量日志", "fields": {}},
                    {"name": "Fortinet FortiGate 应用控制", "log_type": "syslog", "device_type": "firewall", "level": "WARNING", "template": "{timestamp_syslog} {hostname} date={timestamp_mysql} time={timestamp_syslog} type=app-ctrl subtype=signature level=warning vd=root appid={random_int_100_10000} appcat=\"{random_str}\" app=\"{random_str}\" action={device_action} srcip={ip} dstip={ip} srcport={random_num} dstport={random_num}", "description": "FortiGate应用控制日志", "fields": {}},
                    {"name": "Snort IDS 告警日志", "log_type": "syslog", "device_type": "ids", "level": "WARNING", "template": "{timestamp_syslog} {hostname} snort[{random_int_1000_10000}]: [{random_int_1_10}:{random_int_1000_10000}:{random_int_1_10}] GPL {attack_type} id={random_int_1000_10000} \"{error_message}\" {ip}:{random_num} -> {ip}:{random_num}", "description": "Snort IDS告警日志", "fields": {}},
                    {"name": "Snort IDS 暴力破解检测", "log_type": "syslog", "device_type": "ids", "level": "CRITICAL", "template": "{timestamp_syslog} {hostname} snort[{random_int_1000_10000}]: [{random_int_1_10}:{random_int_1000_10000}:{random_int_1_10}] {attack_type} [Classification: Attempted Admin] [Priority: {random_int_1_5}] protocol {random_str} {ip}:{random_num} -> {ip}:{random_num}", "description": "Snort IDS暴力破解检测", "fields": {}},
                    {"name": "Suricata IDS 告警", "log_type": "syslog", "device_type": "ids", "level": "CRITICAL", "template": "{timestamp_syslog} {hostname} suricata[{random_int_1000_10000}]: [{random_int_1_10}:{random_int_1000_10000}:{random_int_1_10}] ET EXPLOIT {attack_type} Attempt {ip}:{random_num} -> {ip}:{random_num}", "description": "Suricata IDS告警", "fields": {}},
                    {"name": "Linux SSH 登录失败", "log_type": "syslog", "device_type": "os", "level": "WARNING", "template": "{timestamp_syslog} {hostname} sshd[{random_int_1000_10000}]: Failed password for {user} from {ip} port {random_num} ssh2", "description": "Linux SSH登录失败", "fields": {}},
                    {"name": "Linux SSH 非法用户登录", "log_type": "syslog", "device_type": "os", "level": "WARNING", "template": "{timestamp_syslog} {hostname} sshd[{random_int_1000_10000}]: Failed password for invalid user {user} from {ip} port {random_num} ssh2", "description": "Linux SSH非法用户登录失败", "fields": {}},
                    {"name": "Linux SSH 登录成功", "log_type": "syslog", "device_type": "os", "level": "INFO", "template": "{timestamp_syslog} {hostname} sshd[{random_int_1000_10000}]: Accepted {random_str} for {user} from {ip} port {random_num} ssh2", "description": "Linux SSH登录成功", "fields": {}},
                    {"name": "Linux SSH 断开连接", "log_type": "syslog", "device_type": "os", "level": "INFO", "template": "{timestamp_syslog} {hostname} sshd[{random_int_1000_10000}]: Received disconnect from {ip} port {random_num}: {random_int_1_100}: {error_message} [preauth]", "description": "Linux SSH断开连接", "fields": {}},
                    {"name": "Linux Sudo 权限提升", "log_type": "syslog", "device_type": "os", "level": "WARNING", "template": "{timestamp_syslog} {hostname} sudo: {user} : TTY={random_str} ; PWD=/home/{user} ; USER=root ; COMMAND={random_str}", "description": "Linux sudo权限提升", "fields": {}},
                    {"name": "Linux Sudo 失败", "log_type": "syslog", "device_type": "os", "level": "ERROR", "template": "{timestamp_syslog} {hostname} sudo: {user} : command not allowed ; TTY={random_str} ; PWD=/home/{user} ; USER=root ; COMMAND={random_str}", "description": "Linux sudo命令失败", "fields": {}},
                    {"name": "Linux Cron 任务执行", "log_type": "syslog", "device_type": "os", "level": "INFO", "template": "{timestamp_syslog} {hostname} CRON[{random_int_1000_10000}]: ({user}) CMD ({random_str} >> /var/log/{random_str}.log 2>&1)", "description": "Linux计划任务执行", "fields": {}},
                    {"name": "Linux PAM 认证失败", "log_type": "syslog", "device_type": "os", "level": "WARNING", "template": "{timestamp_syslog} {hostname} pam_unix({random_str}:auth): authentication failure; logname= uid=0 euid=0 tty={random_str} ruser= rhost={ip} user={user}", "description": "Linux PAM认证失败", "fields": {}},
                    {"name": "Nginx 访问日志", "log_type": "json", "device_type": "application", "level": "INFO", "template": '{"time":"{timestamp}","remote_addr":"{ip}","remote_user":"{user}","request":"{http_request}","status":{random_status},"body_bytes_sent":{random_int_1_100000},"request_time":{random_float},"http_referer":"{http_referer}","http_user_agent":"{user_agent}","upstream_addr":"127.0.0.1:8080","upstream_response_time":"{random_float}","server_name":"{hostname}.example.com","http_x_forwarded_for":"{ip}"}', "description": "Nginx访问日志JSON格式", "fields": {}},
                    {"name": "Nginx 错误日志", "log_type": "syslog", "device_type": "application", "level": "ERROR", "template": "{timestamp_syslog} {hostname} [error] {random_int_1000_10000}#0: *{random_int_1000_10000} {error_message} while connecting to upstream, client: {ip}, server: {hostname}.example.com, request: \"{http_request}\", upstream: \"http://127.0.0.1:8080{http_path}\", host: \"{hostname}.example.com\"", "description": "Nginx错误日志", "fields": {}},
                    {"name": "Nginx 警告日志", "log_type": "syslog", "device_type": "application", "level": "WARNING", "template": "{timestamp_syslog} {hostname} [warn] {random_int_1000_10000}#0: *{random_int_1000_10000} an upstream response is buffered to a temporary file {random_str} while reading upstream, client: {ip}, server: {hostname}.example.com, request: \"{http_request}\", upstream: \"http://127.0.0.1:8080{http_path}\", host: \"{hostname}.example.com\"", "description": "Nginx警告日志", "fields": {}},
                    {"name": "Apache 错误日志", "log_type": "syslog", "device_type": "application", "level": "ERROR", "template": "{timestamp_syslog} {hostname} Apache[{random_int_1000_10000}]: [error] [client {ip}] File does not exist: /var/www/html/{http_path}", "description": "Apache错误日志", "fields": {}},
                    {"name": "Apache 访问日志", "log_type": "json", "device_type": "application", "level": "INFO", "template": '{"remote_ip":"{ip}","remote_user":"{user}","request_time":"{timestamp_syslog}","request":"{http_request}","status":{random_status},"bytes_sent":{random_int_1_100000},"http_referer":"{http_referer}","user_agent":"{user_agent}","server":"{hostname}","port":{random_num}}', "description": "Apache访问日志", "fields": {}},
                    {"name": "MySQL 审计日志", "log_type": "json", "device_type": "database", "level": "WARNING", "template": '{"timestamp":"{timestamp}","server":"{hostname}","event_time":"{timestamp_mysql}","command_type":"{http_method}","user":"{user}","host":"{ip}","connection_id":{random_int_1000_10000},"query":"{sql_query}","rows_examined":{random_int_1_100000},"rows_sent":{random_int_1_1000},"execution_time":{random_float},"lock_time":{random_float},"error_code":{random_int_1_1000}}', "description": "MySQL查询审计日志", "fields": {}},
                    {"name": "MySQL 错误日志", "log_type": "json", "device_type": "database", "level": "ERROR", "template": '{"timestamp":"{timestamp}","level":"error","message":"{error_message} for user \'{user}\'@\'{ip}\' (using password: {status})","error_code":{random_int_1000_10000},"thread_id":{random_int_1000_10000},"sql_state":"{random_str}"}', "description": "MySQL错误日志", "fields": {}},
                    {"name": "MySQL 连接日志", "log_type": "json", "device_type": "database", "level": "INFO", "template": '{"timestamp":"{timestamp}","level":"info","message":"Connection received from {ip}:{random_num}","user":"{user}","database":"{random_str}","protocol":"TCP/IP","ssl_version":"{random_str}","ssl_cipher":"{random_str}"}', "description": "MySQL连接日志", "fields": {}},
                    {"name": "PostgreSQL 审计日志", "log_type": "json", "device_type": "database", "level": "INFO", "template": '{"timestamp":"{timestamp}","db":"{random_str}","user":"{user}","client_addr":"{ip}","client_port":{random_num},"command":"{http_method}","relation":"{sql_table}","operation":"{http_method}","query":"{sql_query}","execution_time":{random_float},"rows":{random_int_1_1000}}', "description": "PostgreSQL审计日志", "fields": {}},
                    {"name": "PostgreSQL 连接日志", "log_type": "json", "device_type": "database", "level": "INFO", "template": '{"timestamp":"{timestamp}","level":"log","message":"connection received: host={ip} port={random_num}","db":"{random_str}","user":"{user}","application_name":"{random_str}"}', "description": "PostgreSQL连接日志", "fields": {}},
                    {"name": "PostgreSQL 慢查询日志", "log_type": "json", "device_type": "database", "level": "WARNING", "template": '{"timestamp":"{timestamp}","db":"{random_str}","user":"{user}","duration":{random_float},"query":"{sql_query}","calls":{random_int_1_100},"rows":{random_int_1_1000},"shared_hit":{random_int_1_1000},"shared_read":{random_int_1_1000}}', "description": "PostgreSQL慢查询日志", "fields": {}},
                    {"name": "Windows Security 4624", "log_type": "windows_event", "device_type": "server", "level": "INFO", "template": "<Event><TimeCreated SystemTime='{timestamp}'/><EventID>4624</EventID><Level>Information</Level><Computer>{hostname}.example.com</Computer><Data>Account Name: {user} | Source IP: {ip} | Logon Type: {random_int_1_10} | Logon Process: {random_str} | Authentication Package: {random_str} | Workstation Name: {hostname} | Logon GUID: {uuid}</Data></Event>", "description": "Windows账户登录成功", "fields": {}},
                    {"name": "Windows Security 4625", "log_type": "windows_event", "device_type": "server", "level": "WARNING", "template": "<Event><TimeCreated SystemTime='{timestamp}'/><EventID>4625</EventID><Level>Warning</Level><Computer>{hostname}.example.com</Computer><Data>Account Name: {user} | Failure Reason: {error_message} | Source IP: {ip} | Logon Type: {random_int_1_10} | Process Name: C:\\Windows\\System32\\{random_str}.exe | Status: 0xc000006d</Data></Event>", "description": "Windows账户登录失败", "fields": {}},
                    {"name": "Windows Security 4672", "log_type": "windows_event", "device_type": "server", "level": "WARNING", "template": "<Event><TimeCreated SystemTime='{timestamp}'/><EventID>4672</EventID><Level>Warning</Level><Computer>{hostname}.example.com</Computer><Data>Account Name: {user} | Privileges: SeSecurityPrivilege, SeBackupPrivilege, SeRestorePrivilege, SeTakeOwnershipPrivilege, SeDebugPrivilege | Logon ID: {random_int_1000_10000}</Data></Event>", "description": "Windows特殊权限分配", "fields": {}},
                    {"name": "Windows Security 4720", "log_type": "windows_event", "device_type": "server", "level": "WARNING", "template": "<Event><TimeCreated SystemTime='{timestamp}'/><EventID>4720</EventID><Level>Warning</Level><Computer>{hostname}.example.com</Computer><Data>Account Name: {user} | Account Domain: {random_str} | New Account Name: {user} | Created By: {user} | Target Server: {hostname} | SAM Account Name: {user}</Data></Event>", "description": "Windows账户创建事件", "fields": {}},
                    {"name": "CEF Cisco ASA", "log_type": "cef", "device_type": "firewall", "level": "WARNING", "template": "CEF:0|Cisco|ASA|{random_float}|{random_int_1000_10000}|{device_action} connection from {random_str} to {random_str}|{random_int_1_10}|rt={timestamp} src={ip} spt={random_num} dst={ip} dpt={random_num} act={device_action} acl={random_str} msg={error_message}", "description": "Cisco ASA CEF格式日志", "fields": {}},
                    {"name": "CEF Palo Alto", "log_type": "cef", "device_type": "firewall", "level": "WARNING", "template": "CEF:0|Palo Alto Networks|Firewall|{random_float}|TRAFFIC|{device_action} traffic|{random_int_1_10}|rt={timestamp} src={ip} dst={ip} spt={random_num} dpt={random_num} app={random_str} proto={random_int_1_20} srcZone={random_str} dstZone={random_str} rule={random_str}", "description": "Palo Alto防火墙CEF格式", "fields": {}},
                    {"name": "LEEF HP ArcSight", "log_type": "leef", "device_type": "firewall", "level": "WARNING", "template": "LEEF:1.0|HP|ArcSight|{random_float}|{random_int_100_1000}|{attack_type}|cat={random_str} src={ip} user={user} sigID={random_int_1000_10000} sev={random_int_1_10} msg={error_message} srcPort={random_num} dstPort={random_num}", "description": "HP ArcSight LEEF格式", "fields": {}},
                    {"name": "Kubernetes Pod 日志", "log_type": "json", "device_type": "application", "level": "ERROR", "template": '{"timestamp":"{timestamp}","level":"{level}","message":"{error_message}: {http_method} {http_path} timeout {random_int_1_100}s","pod":"{random_str}-{random_int_1_100}","namespace":"{random_str}","node":"{hostname}.internal","container":"{random_str}","svc":"{random_str}-service","trace_id":"{uuid}","span_id":"{random_str}"}', "description": "Kubernetes Pod日志", "fields": {}},
                    {"name": "Kubernetes 事件日志", "log_type": "json", "device_type": "application", "level": "WARNING", "template": '{"timestamp":"{timestamp}","kind":"Event","apiVersion":"v1","type":"{status}","reason":"{random_str}","message":"{error_message}","involvedObject":{"name":"{random_str}-{random_int_1_100}","namespace":"{random_str}","kind":"{random_str}"},"source":{"component":"{random_str}","host":"{hostname}.internal"},"firstTimestamp":"{timestamp}","lastTimestamp":"{timestamp}"}', "description": "Kubernetes事件日志", "fields": {}},
                    {"name": "Docker 容器日志", "log_type": "json", "device_type": "application", "level": "WARNING", "template": '{"timestamp":"{timestamp}","log":"{hostname} {random_str}[{random_int_1_100}]: {timestamp_mysql} [{random_str}] {random_int_1000_10000}#{random_int_1_10}: *{random_int_1000_10000} {error_message}","stream":"{random_str}","container_id":"{random_str}","container_name":"{random_str}-{random_int_1_100}","image":"{random_str}:{random_float}"}', "description": "Docker容器日志", "fields": {}},
                    {"name": "AWS CloudTrail", "log_type": "json", "device_type": "application", "level": "WARNING", "template": '{"eventTime":"{timestamp}","eventSource":"{random_str}.amazonaws.com","eventName":"{random_str}","awsRegion":"{random_str}","sourceIPAddress":"{ip}","userAgent":"{user_agent}","userIdentity":{"type":"IAMUser","principalId":"AIDA{random_str}","arn":"arn:aws:iam::{random_int_100000000000_999999999999}:user/{user}","accountId":"{random_int_100000000000_999999999999"},"responseElements":{"{random_str}":"{status}"},"additionalEventData":{"MFAUsed":"{status}","LoginTo":"https://console.aws.amazon.com"}}', "description": "AWS CloudTrail日志", "fields": {}},
                    {"name": "AWS CloudTrail API调用", "log_type": "json", "device_type": "application", "level": "INFO", "template": '{"eventTime":"{timestamp}","eventSource":"{random_str}.amazonaws.com","eventName":"{random_str}","awsRegion":"{random_str}","sourceIPAddress":"{ip}","userAgent":"{user_agent}","userIdentity":{"type":"IAMUser","principalId":"AIDA{random_str}","arn":"arn:aws:iam::{random_int_100000000000_999999999999}:user/{user}","accountId":"{random_int_100000000000_999999999999"},"requestID":"{uuid}","resources":[{"accountId":"{random_int_100000000000_999999999999}","type":"AWS::{random_str}::{random_str}"}],"sharedEventID":"{uuid}","requestParameters":{"{random_str}":"{random_str}"}}', "description": "AWS API调用日志", "fields": {}},
                    {"name": "阿里云 ActionTrail", "log_type": "json", "device_type": "application", "level": "INFO", "template": '{"eventId":"{uuid}","eventTime":"{timestamp}","eventSource":"{random_str}.aliyuncs.com","eventType":"ApiCall","regionId":"{random_str}","acsRegion":"{random_str}","userName":"{user}","serviceName":"{random_str}","apiName":"{random_str}","requestParam":{"{random_str}":{random_int_1_100},"{random_str}":"{random_str}"},"sourceIpAddress":"{ip}","userAgent":"{user_agent}","responseStatus":"{status}","responseTime":"{timestamp}","errorCode":"{error_code}"}', "description": "阿里云ActionTrail日志", "fields": {}},
                    {"name": "Sendmail 邮件日志", "log_type": "syslog", "device_type": "application", "level": "WARNING", "template": "{timestamp_syslog} {hostname} sendmail[{random_int_1000_10000}]: {random_str}: from=<{user}@{random_str}.com>, size={random_int_100_10000}, class={random_int_1_10}, nrcpts={random_int_1_10}, msgid=<{uuid}@{random_str}.com>, proto={random_str}, daemon={random_str}, relay=[{ip}]", "description": "Sendmail邮件日志", "fields": {}},
                    {"name": "Postfix 邮件拒绝", "log_type": "syslog", "device_type": "application", "level": "ERROR", "template": "{timestamp_syslog} {hostname} postfix/smtpd[{random_int_1000_10000}]: NOQUEUE: reject: RCPT from {random_str}[{ip}]: {random_int_100_1000} {random_str}; {error_message}", "description": "Postfix邮件拒绝", "fields": {}},
                    {"name": "DHCP 服务器日志", "log_type": "syslog", "device_type": "server", "level": "INFO", "template": "{timestamp_syslog} {hostname} dhcpd[{random_int_1000_10000}]: DHCP{random_str} on {ip} to {mac} ({user}) via {random_str}", "description": "DHCP服务器日志", "fields": {}},
                    {"name": "DNS BIND 查询日志", "log_type": "syslog", "device_type": "server", "level": "INFO", "template": "{timestamp_syslog} {hostname} named[{random_int_1000_10000}]: client {ip}#{random_num}: query: {random_str}.{random_str}.com IN {random_str} +{random_str} ({ip})", "description": "DNS BIND查询日志", "fields": {}},
                    {"name": "DNS BIND 查询拒绝", "log_type": "syslog", "device_type": "server", "level": "WARNING", "template": "{timestamp_syslog} {hostname} named[{random_int_1000_10000}]: client {ip}#{random_num}: query ({random_str}) denied", "description": "DNS查询被拒绝", "fields": {}},
                    {"name": "SSL/TLS 证书错误", "log_type": "json", "device_type": "application", "level": "ERROR", "template": '{"timestamp":"{timestamp}","level":"error","message":"SSL handshake failed: {error_message}","remote_addr":"{ip}","remote_port":{random_num},"hostname":"{hostname}","ssl_version":"{random_str}","ssl_error":"{random_str}","subject":"CN={random_str}.com","issuer":"CN={random_str} CA","valid_from":"{timestamp}","valid_until":"{timestamp}"}', "description": "SSL/TLS证书错误", "fields": {}},
                    {"name": "Redis 访问日志", "log_type": "json", "device_type": "database", "level": "INFO", "template": '{"timestamp":"{timestamp}","db":{random_int_1_16},"command":"{random_str}","key":"{random_str}:{random_str}:{random_num}","duration_ms":{random_int_1_1000},"client":"{ip}:{random_num}","flags":"{random_str}","username":"{user}","memory_usage":{random_int_100_10000}}', "description": "Redis访问日志", "fields": {}},
                    {"name": "Redis 认证失败", "log_type": "json", "device_type": "database", "level": "WARNING", "template": '{"timestamp":"{timestamp}","level":"warning","message":"{error_message} for {random_str} command","client":"{ip}:{random_num}","modules":"{random_str}","username":"{user}","attempts":{random_int_1_10}}', "description": "Redis认证失败", "fields": {}},
                    {"name": "Linux 系统启动", "log_type": "syslog", "device_type": "os", "level": "INFO", "template": "{timestamp_syslog} {hostname} systemd[1]: Starting {random_str}...", "description": "Linux系统启动日志", "fields": {}},
                    {"name": "Linux 服务状态", "log_type": "syslog", "device_type": "os", "level": "INFO", "template": "{timestamp_syslog} {hostname} systemd[1]: {random_str}.service: Succeeded.", "description": "Linux服务状态日志", "fields": {}},
                    {"name": "Linux 内核消息", "log_type": "syslog", "device_type": "os", "level": "WARNING", "template": "{timestamp_syslog} {hostname} kernel: [{random_float}] {random_str}: {error_message}", "description": "Linux内核消息", "fields": {}},
                    {"name": "FTP 登录日志", "log_type": "syslog", "device_type": "application", "level": "INFO", "template": "{timestamp_syslog} {hostname} vsftpd[{random_int_1000_10000}]: [{user}] OK LOGIN: Client \"{ip}\"", "description": "FTP登录日志", "fields": {}},
                    {"name": "FTP 上传日志", "log_type": "syslog", "device_type": "application", "level": "INFO", "template": "{timestamp_syslog} {hostname} vsftpd[{random_int_1000_10000}]: [{user}] UPLOAD: Client \"{ip}\", \"{random_str}\", {random_int_1_100000} bytes", "description": "FTP上传日志", "fields": {}},
                    {"name": "SFTP 日志", "log_type": "syslog", "device_type": "application", "level": "INFO", "template": "{timestamp_syslog} {hostname} sshd[{random_int_1000_10000}]: subsystem request for sftp by user {user} from {ip} port {random_num}", "description": "SFTP日志", "fields": {}}
                ]

                for template_data in default_templates:
                    db_template = LogTemplateDB(
                        id=str(uuid.uuid4()),
                        name=template_data["name"],
                        log_type=LogType(template_data["log_type"]),
                        device_type=DeviceType(template_data["device_type"]),
                        level=LogLevel(template_data["level"]),
                        template=template_data["template"],
                        description=template_data["description"],
                        fields=json.dumps(template_data["fields"]) if template_data["fields"] else None,
                        enabled=True
                    )
                    db.add(db_template)

            if db.query(TransportConfigDB).count() == 0:
                default_transports = [
                    {"name": "本地UDP 514", "protocol": "udp", "host": "127.0.0.1", "port": 514, "timeout": 10, "buffer_size": 4096},
                    {"name": "本地TCP 514", "protocol": "tcp", "host": "127.0.0.1", "port": 514, "timeout": 10, "buffer_size": 4096}
                ]

                for transport_data in default_transports:
                    db_transport = TransportConfigDB(
                        id=str(uuid.uuid4()),
                        name=transport_data["name"],
                        protocol=TransportProtocol(transport_data["protocol"]),
                        host=transport_data["host"],
                        port=transport_data["port"],
                        timeout=transport_data["timeout"],
                        buffer_size=transport_data["buffer_size"],
                        enabled=True
                    )
                    db.add(db_transport)

            db.commit()
        finally:
            db.close()

    def _get_session(self, db: Session = None) -> Session:
        if db is not None:
            return db
        from src.storage.database import SessionLocal
        return SessionLocal()

    def _close_session(self, db: Session, owned: bool):
        if owned:
            db.close()

    def get_template(self, template_id: str, db: Session = None) -> LogTemplate | None:
        owned = db is None
        db = self._get_session(db)
        try:
            db_template = db.query(LogTemplateDB).filter(LogTemplateDB.id == template_id).first()
            if db_template:
                return self._convert_template_db_to_schema(db_template)
            return None
        finally:
            self._close_session(db, owned)

    def get_all_templates(self, db: Session = None) -> list[LogTemplate]:
        owned = db is None
        db = self._get_session(db)
        try:
            db_templates = db.query(LogTemplateDB).all()
            return [self._convert_template_db_to_schema(t) for t in db_templates]
        finally:
            self._close_session(db, owned)

    def save_template(self, template: LogTemplate, db: Session = None) -> LogTemplate:
        owned = db is None
        db = self._get_session(db)
        try:
            if template.id:
                existing = db.query(LogTemplateDB).filter(LogTemplateDB.id == template.id).first()
                if existing:
                    self._create_template_version(existing, "update", db)
                    existing.name = template.name
                    existing.log_type = LogType(template.log_type.value)
                    existing.device_type = DeviceType(template.device_type.value)
                    existing.level = LogLevel(template.level.value)
                    existing.template = template.template
                    existing.description = template.description
                    existing.fields = json.dumps(template.fields) if template.fields else None
                    existing.enabled = template.enabled
                    db.commit()
                    db.refresh(existing)
                    self.add_audit_log("template.update", "template", existing.id, f"更新模板: {existing.name}", db=db)
                    db.commit()
                    return self._convert_template_db_to_schema(existing)
            else:
                template.id = str(uuid.uuid4())

            db_template = self._convert_template_schema_to_db(template)
            db.add(db_template)
            db.commit()
            db.refresh(db_template)
            self._create_template_version(db_template, "create", db)
            self.add_audit_log("template.create", "template", db_template.id, f"创建模板: {db_template.name}", db=db)
            db.commit()
            return self._convert_template_db_to_schema(db_template)
        finally:
            self._close_session(db, owned)

    def delete_template(self, template_id: str, db: Session = None) -> bool:
        owned = db is None
        db = self._get_session(db)
        try:
            db_template = db.query(LogTemplateDB).filter(LogTemplateDB.id == template_id).first()
            if db_template:
                self._create_template_version(db_template, "delete", db)
                self.add_audit_log("template.delete", "template", template_id, f"删除模板: {db_template.name}", db=db)
                db.delete(db_template)
                db.commit()
                return True
            return False
        finally:
            self._close_session(db, owned)

    def _create_template_version(self, db_template: LogTemplateDB, change_note: str, db: Session):
        version_count = db.query(TemplateVersionDB).filter(
            TemplateVersionDB.template_id == db_template.id
        ).count()
        version = TemplateVersionDB(
            id=str(uuid.uuid4()),
            template_id=db_template.id,
            version_number=version_count + 1,
            name=db_template.name,
            log_type=db_template.log_type.value if hasattr(db_template.log_type, "value") else str(db_template.log_type),
            device_type=db_template.device_type.value if hasattr(db_template.device_type, "value") else str(db_template.device_type),
            level=db_template.level.value if hasattr(db_template.level, "value") else str(db_template.level),
            template=db_template.template,
            description=db_template.description,
            fields=db_template.fields,
            change_note=change_note,
        )
        db.add(version)
        db.flush()

    def get_template_versions(self, template_id: str, db: Session = None) -> list[dict]:
        owned = db is None
        db = self._get_session(db)
        try:
            versions = db.query(TemplateVersionDB).filter(
                TemplateVersionDB.template_id == template_id
            ).order_by(TemplateVersionDB.version_number.desc()).all()
            return [
                {
                    "id": item.id,
                    "template_id": item.template_id,
                    "version_number": item.version_number,
                    "name": item.name,
                    "log_type": item.log_type,
                    "device_type": item.device_type,
                    "level": item.level,
                    "template": item.template,
                    "description": item.description,
                    "fields": json.loads(item.fields) if item.fields else {},
                    "change_note": item.change_note,
                    "created_at": item.created_at.isoformat() if item.created_at else None,
                }
                for item in versions
            ]
        finally:
            self._close_session(db, owned)

    def restore_template_version(self, version_id: str, db: Session = None) -> LogTemplate | None:
        owned = db is None
        db = self._get_session(db)
        try:
            version = db.query(TemplateVersionDB).filter(TemplateVersionDB.id == version_id).first()
            if not version:
                return None
            existing = db.query(LogTemplateDB).filter(LogTemplateDB.id == version.template_id).first()
            if not existing:
                return None
            self._create_template_version(existing, "restore-before", db)
            existing.name = version.name
            existing.log_type = LogType(version.log_type)
            existing.device_type = DeviceType(version.device_type)
            existing.level = LogLevel(version.level)
            existing.template = version.template
            existing.description = version.description
            existing.fields = json.dumps(version.fields) if isinstance(version.fields, dict) else version.fields
            db.commit()
            db.refresh(existing)
            self.add_audit_log("template.restore", "template", existing.id, f"恢复模板版本: v{version.version_number}", db=db)
            db.commit()
            return self._convert_template_db_to_schema(existing)
        finally:
            self._close_session(db, owned)

    def add_audit_log(
        self,
        action: str,
        resource_type: str,
        resource_id: str | None = None,
        summary: str | None = None,
        details: dict | None = None,
        actor: str = "system",
        db: Session = None,
    ) -> dict:
        owned = db is None
        db = self._get_session(db)
        try:
            audit = AuditLogDB(
                id=str(uuid.uuid4()),
                actor=actor,
                action=action,
                resource_type=resource_type,
                resource_id=resource_id,
                summary=summary,
                details=json.dumps(details or {}, ensure_ascii=False),
            )
            db.add(audit)
            if owned:
                db.commit()
            else:
                db.flush()
            return {
                "id": audit.id,
                "actor": audit.actor,
                "action": audit.action,
                "resource_type": audit.resource_type,
                "resource_id": audit.resource_id,
                "summary": audit.summary,
                "details": details or {},
                "created_at": audit.created_at.isoformat() if audit.created_at else None,
            }
        finally:
            self._close_session(db, owned)

    def get_audit_logs(self, limit: int = 100, offset: int = 0, db: Session = None) -> dict:
        owned = db is None
        db = self._get_session(db)
        try:
            query = db.query(AuditLogDB)
            total = query.count()
            rows = query.order_by(AuditLogDB.created_at.desc()).offset(offset).limit(limit).all()
            data = []
            for row in rows:
                try:
                    details = json.loads(row.details) if row.details else {}
                except Exception:
                    details = {}
                data.append({
                    "id": row.id,
                    "actor": row.actor,
                    "action": row.action,
                    "resource_type": row.resource_type,
                    "resource_id": row.resource_id,
                    "summary": row.summary,
                    "details": details,
                    "created_at": row.created_at.isoformat() if row.created_at else None,
                })
            return {"total": total, "offset": offset, "limit": limit, "data": data}
        finally:
            self._close_session(db, owned)

    def get_transport(self, transport_id: str, db: Session = None) -> TransportConfig | None:
        owned = db is None
        db = self._get_session(db)
        try:
            db_transport = db.query(TransportConfigDB).filter(TransportConfigDB.id == transport_id).first()
            if db_transport:
                return self._convert_transport_db_to_schema(db_transport)
            return None
        finally:
            self._close_session(db, owned)

    def get_all_transports(self, db: Session = None) -> list[TransportConfig]:
        owned = db is None
        db = self._get_session(db)
        try:
            db_transports = db.query(TransportConfigDB).all()
            return [self._convert_transport_db_to_schema(t) for t in db_transports]
        finally:
            self._close_session(db, owned)

    def save_transport(self, transport: TransportConfig, db: Session = None) -> TransportConfig:
        owned = db is None
        db = self._get_session(db)
        try:
            if transport.id:
                existing = db.query(TransportConfigDB).filter(TransportConfigDB.id == transport.id).first()
                if existing:
                    existing.name = transport.name
                    existing.protocol = TransportProtocol(transport.protocol.value)
                    existing.host = transport.host
                    existing.port = transport.port
                    existing.timeout = transport.timeout
                    existing.buffer_size = transport.buffer_size
                    existing.enabled = transport.enabled
                    db.commit()
                    db.refresh(existing)
                    return self._convert_transport_db_to_schema(existing)
            else:
                transport.id = str(uuid.uuid4())

            db_transport = self._convert_transport_schema_to_db(transport)
            db.add(db_transport)
            db.commit()
            db.refresh(db_transport)
            return self._convert_transport_db_to_schema(db_transport)
        finally:
            self._close_session(db, owned)

    def delete_transport(self, transport_id: str, db: Session = None) -> bool:
        owned = db is None
        db = self._get_session(db)
        try:
            db_transport = db.query(TransportConfigDB).filter(TransportConfigDB.id == transport_id).first()
            if db_transport:
                db.delete(db_transport)
                db.commit()
                return True
            return False
        finally:
            self._close_session(db, owned)

    def delete_test_result(self, result_id: str, db: Session = None) -> bool:
        owned = db is None
        db = self._get_session(db)
        try:
            db_result = db.query(TestResultDB).filter(TestResultDB.id == result_id).first()
            if db_result:
                db.delete(db_result)
                db.commit()
                return True
            return False
        finally:
            self._close_session(db, owned)

    def save_sent_log(self, template_id: str, transport_id: str, content: str, level: str, device_type: str, status: str = "pending", error_message: str = None, db: Session = None):
        owned = db is None
        db = self._get_session(db)
        try:
            sent_log = SentLogDB(
                id=str(uuid.uuid4()),
                template_id=template_id,
                transport_id=transport_id,
                content=content,
                level=LogLevel(level),
                device_type=DeviceType(device_type),
                status=status,
                error_message=error_message
            )
            db.add(sent_log)
            db.commit()
        finally:
            self._close_session(db, owned)

    def get_sent_logs(
        self,
        limit: int = 100,
        offset: int = 0,
        template_id: str = None,
        transport_id: str = None,
        level: str = None,
        status: str = None,
        start_time: str = None,
        end_time: str = None,
        search_keyword: str = None,
        db: Session = None
    ) -> dict:
        owned = db is None
        db = self._get_session(db)
        try:
            query = db.query(SentLogDB)

            if template_id:
                query = query.filter(SentLogDB.template_id == template_id)
            if transport_id:
                query = query.filter(SentLogDB.transport_id == transport_id)
            if level:
                query = query.filter(SentLogDB.level == LogLevel(level))
            if status:
                query = query.filter(SentLogDB.status == status)
            if start_time:
                query = query.filter(SentLogDB.sent_at >= start_time)
            if end_time:
                query = query.filter(SentLogDB.sent_at <= end_time)
            if search_keyword:
                query = query.filter(SentLogDB.content.contains(search_keyword))

            total = query.count()
            logs = query.order_by(SentLogDB.sent_at.desc()).offset(offset).limit(limit).all()

            result = []
            for log in logs:
                result.append({
                    "id": log.id,
                    "template_id": log.template_id,
                    "transport_id": log.transport_id,
                    "content": log.content,
                    "level": log.level.value,
                    "device_type": log.device_type.value,
                    "status": log.status,
                    "error_message": log.error_message,
                    "sent_at": log.sent_at.isoformat()
                })
            return {
                "total": total,
                "offset": offset,
                "limit": limit,
                "data": result
            }
        finally:
            self._close_session(db, owned)

    def get_sent_logs_by_template(self, template_id: str, limit: int = 100, db: Session = None) -> list[dict]:
        owned = db is None
        db = self._get_session(db)
        try:
            logs = db.query(SentLogDB).filter(SentLogDB.template_id == template_id).order_by(SentLogDB.sent_at.desc()).limit(limit).all()
            result = []
            for log in logs:
                result.append({
                    "id": log.id,
                    "template_id": log.template_id,
                    "transport_id": log.transport_id,
                    "content": log.content,
                    "level": log.level.value,
                    "device_type": log.device_type.value,
                    "status": log.status,
                    "error_message": log.error_message,
                    "sent_at": log.sent_at.isoformat()
                })
            return result
        finally:
            self._close_session(db, owned)

    def save_test_result(self, result: TestResult, db: Session = None) -> TestResult:
        owned = db is None
        db = self._get_session(db)
        try:
            from datetime import datetime
            start_dt = datetime.fromisoformat(result.start_time) if isinstance(result.start_time, str) else result.start_time
            end_dt = datetime.fromisoformat(result.end_time) if isinstance(result.end_time, str) else result.end_time

            db_result = TestResultDB(
                id=result.id or str(uuid.uuid4()),
                test_name=result.test_name,
                template_ids=json.dumps(result.template_ids) if result.template_ids else None,
                transport_id=result.transport_id or None,
                start_time=start_dt,
                end_time=end_dt,
                total_logs=result.total_logs,
                sent_logs=result.sent_logs,
                failed_logs=result.failed_logs,
                avg_latency=result.avg_latency,
                max_latency=result.max_latency,
                min_latency=result.min_latency,
                throughput=result.throughput,
                details=json.dumps(result.details) if result.details else None
            )
            db.add(db_result)
            db.commit()
            db.refresh(db_result)
            result.id = db_result.id
            return result
        finally:
            self._close_session(db, owned)

    def get_test_result(self, result_id: str, db: Session = None) -> TestResult | None:
        owned = db is None
        db = self._get_session(db)
        try:
            db_result = db.query(TestResultDB).filter(TestResultDB.id == result_id).first()
            if db_result:
                details = {}
                if db_result.details:
                    try:
                        details = json.loads(db_result.details)
                    except Exception:
                        details = {}

                template_ids = []
                if db_result.template_ids:
                    try:
                        template_ids = json.loads(db_result.template_ids)
                    except Exception:
                        template_ids = []

                return TestResult(
                    id=db_result.id,
                    test_name=db_result.test_name,
                    template_ids=template_ids,
                    transport_id=db_result.transport_id,
                    start_time=db_result.start_time,
                    end_time=db_result.end_time,
                    total_logs=db_result.total_logs,
                    sent_logs=db_result.sent_logs,
                    failed_logs=db_result.failed_logs,
                    avg_latency=db_result.avg_latency,
                    max_latency=db_result.max_latency,
                    min_latency=db_result.min_latency,
                    throughput=db_result.throughput,
                    details=details
                )
            return None
        finally:
            self._close_session(db, owned)

    def get_all_test_results(self, db: Session = None) -> list[TestResult]:
        owned = db is None
        db = self._get_session(db)
        try:
            db_results = db.query(TestResultDB).order_by(TestResultDB.start_time.desc()).all()
            results = []
            for db_result in db_results:
                details = {}
                if db_result.details:
                    try:
                        details = json.loads(db_result.details)
                    except Exception:
                        details = {}

                template_ids = []
                if db_result.template_ids:
                    try:
                        template_ids = json.loads(db_result.template_ids)
                    except Exception:
                        template_ids = []

                results.append(TestResult(
                    id=db_result.id,
                    test_name=db_result.test_name,
                    template_ids=template_ids,
                    transport_id=db_result.transport_id,
                    start_time=db_result.start_time.isoformat() if db_result.start_time else "",
                    end_time=db_result.end_time.isoformat() if db_result.end_time else "",
                    total_logs=db_result.total_logs,
                    sent_logs=db_result.sent_logs,
                    failed_logs=db_result.failed_logs,
                    avg_latency=db_result.avg_latency,
                    max_latency=db_result.max_latency,
                    min_latency=db_result.min_latency,
                    throughput=db_result.throughput,
                    details=details
                ))
            return results
        finally:
            self._close_session(db, owned)

    def get_all_scheduled_tasks(self, db: Session = None) -> list[dict]:
        owned = db is None
        db = self._get_session(db)
        try:
            db_tasks = db.query(ScheduledTaskDB).order_by(ScheduledTaskDB.created_at.desc()).all()
            return [{
                "id": t.id,
                "name": t.name,
                "template_id": t.template_id,
                "transport_id": t.transport_id,
                "interval_seconds": t.interval_seconds,
                "count_per_run": t.count_per_run,
                "enabled": t.enabled,
                "status": t.status,
            } for t in db_tasks]
        finally:
            self._close_session(db, owned)

    def get_scheduled_task(self, task_id: str, db: Session = None) -> dict | None:
        owned = db is None
        db = self._get_session(db)
        try:
            t = db.query(ScheduledTaskDB).filter(ScheduledTaskDB.id == task_id).first()
            if t:
                return {
                    "id": t.id,
                    "name": t.name,
                    "template_id": t.template_id,
                    "transport_id": t.transport_id,
                    "interval_seconds": t.interval_seconds,
                    "count_per_run": t.count_per_run,
                    "enabled": t.enabled,
                    "status": t.status,
                }
            return None
        finally:
            self._close_session(db, owned)

    def save_scheduled_task(self, task_id: str, name: str, template_id: str, transport_id: str,
                           interval_seconds: int, count_per_run: int, status: str = "running",
                           enabled: bool = True, db: Session = None):
        owned = db is None
        db = self._get_session(db)
        try:
            existing = db.query(ScheduledTaskDB).filter(ScheduledTaskDB.id == task_id).first()
            if existing:
                existing.name = name
                existing.template_id = template_id
                existing.transport_id = transport_id
                existing.interval_seconds = interval_seconds
                existing.count_per_run = count_per_run
                existing.status = status
                existing.enabled = enabled
            else:
                db_task = ScheduledTaskDB(
                    id=task_id,
                    name=name,
                    template_id=template_id,
                    transport_id=transport_id,
                    interval_seconds=interval_seconds,
                    count_per_run=count_per_run,
                    status=status,
                    enabled=enabled,
                )
                db.add(db_task)
            db.commit()
        finally:
            self._close_session(db, owned)

    def delete_scheduled_task(self, task_id: str, db: Session = None) -> bool:
        owned = db is None
        db = self._get_session(db)
        try:
            db_task = db.query(ScheduledTaskDB).filter(ScheduledTaskDB.id == task_id).first()
            if db_task:
                db.delete(db_task)
                db.commit()
                return True
            return False
        finally:
            self._close_session(db, owned)

    def update_scheduled_task_status(self, task_id: str, status: str, db: Session = None):
        owned = db is None
        db = self._get_session(db)
        try:
            db_task = db.query(ScheduledTaskDB).filter(ScheduledTaskDB.id == task_id).first()
            if db_task:
                db_task.status = status
                db.commit()
        finally:
            self._close_session(db, owned)

    def cleanup_sent_logs(self, retention_days: int = 30, db: Session = None) -> int:
        from datetime import datetime, timedelta
        owned = db is None
        db = self._get_session(db)
        try:
            cutoff = datetime.utcnow() - timedelta(days=retention_days)
            deleted = db.query(SentLogDB).filter(SentLogDB.sent_at < cutoff).delete()
            db.commit()
            return deleted
        finally:
            self._close_session(db, owned)

    def cleanup_test_results(self, retention_days: int = 90, db: Session = None) -> int:
        from datetime import datetime, timedelta
        owned = db is None
        db = self._get_session(db)
        try:
            cutoff = datetime.utcnow() - timedelta(days=retention_days)
            deleted = db.query(TestResultDB).filter(TestResultDB.start_time < cutoff).delete()
            db.commit()
            return deleted
        finally:
            self._close_session(db, owned)

    def run_cleanup(self, log_retention: int = 30, test_retention: int = 90, db: Session = None) -> dict:
        owned = db is None
        db = self._get_session(db)
        try:
            log_deleted = self.cleanup_sent_logs(log_retention, db)
            test_deleted = self.cleanup_test_results(test_retention, db)
            return {"logs_deleted": log_deleted, "tests_deleted": test_deleted}
        finally:
            if owned:
                db.close()

    def _convert_send_task_db_to_schema(self, db_task: LogSendTaskDB) -> LogSendTask:
        template_ids = []
        if db_task.template_ids:
            try:
                template_ids = json.loads(db_task.template_ids)
            except Exception:
                template_ids = []

        return LogSendTask(
            id=db_task.id,
            name=db_task.name,
            template_ids=template_ids,
            transport_id=db_task.transport_id,
            send_mode=SendMode(db_task.send_mode.value),
            count=db_task.count,
            interval_seconds=db_task.interval_seconds,
            frequency_per_second=db_task.frequency_per_second,
            max_total=db_task.max_total,
            start_time=db_task.start_time,
            end_time=db_task.end_time,
            enabled=db_task.enabled,
            status=db_task.status,
            created_at=db_task.created_at,
            started_at=db_task.started_at,
            sent_count=db_task.sent_count,
            failed_count=db_task.failed_count,
        )

    def _convert_send_task_schema_to_db(self, task: LogSendTask) -> LogSendTaskDB:
        return LogSendTaskDB(
            id=task.id or str(uuid.uuid4()),
            name=task.name,
            template_ids=json.dumps(task.template_ids),
            transport_id=task.transport_id,
            send_mode=SendMode(task.send_mode.value),
            count=task.count,
            interval_seconds=task.interval_seconds,
            frequency_per_second=task.frequency_per_second,
            max_total=task.max_total,
            start_time=task.start_time,
            end_time=task.end_time,
            enabled=task.enabled,
            status=task.status,
            created_at=task.created_at,
            started_at=task.started_at,
            sent_count=task.sent_count,
            failed_count=task.failed_count,
        )

    def save_send_task(self, task: LogSendTask, db: Session = None) -> LogSendTask:
        owned = db is None
        db = self._get_session(db)
        try:
            if task.id:
                existing = db.query(LogSendTaskDB).filter(LogSendTaskDB.id == task.id).first()
                if existing:
                    existing.name = task.name
                    existing.template_ids = json.dumps(task.template_ids)
                    existing.transport_id = task.transport_id
                    existing.send_mode = SendMode(task.send_mode.value)
                    existing.count = task.count
                    existing.interval_seconds = task.interval_seconds
                    existing.frequency_per_second = task.frequency_per_second
                    existing.max_total = task.max_total
                    existing.start_time = task.start_time
                    existing.end_time = task.end_time
                    existing.enabled = task.enabled
                    existing.status = task.status
                    existing.created_at = task.created_at
                    existing.started_at = task.started_at
                    existing.sent_count = task.sent_count
                    existing.failed_count = task.failed_count
                    db.commit()
                    db.refresh(existing)
                    return self._convert_send_task_db_to_schema(existing)

            db_task = self._convert_send_task_schema_to_db(task)
            db.add(db_task)
            db.commit()
            db.refresh(db_task)
            return self._convert_send_task_db_to_schema(db_task)
        finally:
            self._close_session(db, owned)

    def get_send_task(self, task_id: str, db: Session = None) -> LogSendTask | None:
        owned = db is None
        db = self._get_session(db)
        try:
            db_task = db.query(LogSendTaskDB).filter(LogSendTaskDB.id == task_id).first()
            if db_task:
                return self._convert_send_task_db_to_schema(db_task)
            return None
        finally:
            self._close_session(db, owned)

    def get_all_send_tasks(self, db: Session = None) -> list[LogSendTask]:
        owned = db is None
        db = self._get_session(db)
        try:
            db_tasks = db.query(LogSendTaskDB).order_by(LogSendTaskDB.created_at.desc()).all()
            return [self._convert_send_task_db_to_schema(t) for t in db_tasks]
        finally:
            self._close_session(db, owned)

    def delete_send_task(self, task_id: str, db: Session = None) -> bool:
        owned = db is None
        db = self._get_session(db)
        try:
            db_task = db.query(LogSendTaskDB).filter(LogSendTaskDB.id == task_id).first()
            if db_task:
                db.delete(db_task)
                db.commit()
                return True
            return False
        finally:
            self._close_session(db, owned)


storage = DBStorage()
